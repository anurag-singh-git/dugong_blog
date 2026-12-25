#!/usr/bin/env node
/* contrast.js - measure text contrast against the pixels actually painted.
 *
 *   node contrast.js [--plant]
 *
 * WHY THIS IS NOT axe-core, and not a CSS cross-product either. body::before
 * paints a lime glow on every page of this site, so every text node sits on a
 * gradient and axe answers color-contrast with `incomplete`, never
 * `violations` (README 12-05). A cross-product of declared background and
 * declared colour cannot see a gradient, a pseudo-element or an overlay.
 *
 * The method, and it costs two screenshots per page-width:
 *   1. full-page screenshot, frozen, as a reader sees it
 *   2. the same with glyph ink removed only (NOINK: color + -webkit-text-fill-color
 *      transparent, text-shadow none). Backgrounds, borders and images stay.
 *   3. a pixel differing by more than DIFF summed channel units is a glyph
 *      pixel, and image 2 at that pixel is the real painted background.
 *
 * Two traps, each of which produced a false finding before the method settled
 * (README 12-05):
 *   - score ONLY masked pixels. The minimum over an element's whole rect
 *     reported .card-dek at 2.55 when it is 7.40, off one stray border pixel.
 *   - require a background colour to hold >= MIN_SHARE of the element's masked
 *     pixels before scoring it, so antialiasing against an adjacent dark edge
 *     is not a finding.
 *
 * An element whose rect contains no glyph pixel of its own is reported
 * `unmeasured`, never scored as a pass (README 12-07).
 */
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { PNG } = require('pngjs');
const { prepare, assertLanded } = require('./freeze');

const SITE = '/home/claude/qa/site';
const WIDTHS = [375, 1280];
// Any non-zero difference. The two renders are byte-identical except for glyph
// ink, so d>0 IS the glyph footprint, antialiased edges included. A threshold
// of 170/765 (the 12-05 figure) is blind in exactly the region this harness
// hunts: a #d9d9d4 glyph on white differs by 119 and so was reported
// `unmeasured` rather than scored. Planted and watched, 12-15.
const DIFF = 0;          // of 765 summed channel units
const MIN_SHARE = 0.05;  // 5% of an element's masked pixels
const PLANT = process.argv.includes('--plant');

const pages = fs.readdirSync(SITE).filter(f=>f.endsWith('.html'))
  .filter(f=>!fs.readFileSync(path.join(SITE,f),'utf8').includes('http-equiv="refresh"')).sort();

const lin = c => { c/=255; return c<=0.03928 ? c/12.92 : Math.pow((c+0.055)/1.055, 2.4); };
const lum = (r,g,b) => 0.2126*lin(r)+0.7152*lin(g)+0.0722*lin(b);
const ratio = (a,b) => { const l1=lum(...a), l2=lum(...b); return (Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05); };

function floorFor(fs_, weight){
  const bold = parseInt(weight,10) >= 700;
  const large = fs_ >= 24 || (bold && fs_ >= 18.66);
  return large ? 3.0 : 4.5;
}

async function run(){
  const browser = await chromium.launch();
  const out = {widths:WIDTHS, pageWidths:0, elements:0, measured:0, unmeasured:0,
               below:[], worst:[], planted:null, pagesRead:[]};
  const chunks = 2;
  const buckets = Array.from({length:chunks},()=>[]);
  pages.forEach((p,i)=>buckets[i%chunks].push(p));

  await Promise.all(buckets.map(async (bucket) => {
    const ctxPlain = await browser.newContext({deviceScaleFactor:1});
    await prepare(ctxPlain, {mode: PLANT ? 'plant' : 'plain', freeze:true});
    const pPlain = await ctxPlain.newPage();
    const ctxNoink = await browser.newContext({deviceScaleFactor:1});
    await prepare(ctxNoink, {mode:'noink', freeze:true});
    const pNoink = await ctxNoink.newPage();

    for(const f of bucket){
      for(const w of WIDTHS){
        const url = 'file://'+path.join(SITE,f);
        const els = [];
        for(const [pg,isPlain] of [[pPlain,true],[pNoink,false]]){
          await pg.setViewportSize({width:w, height:900});
          await pg.goto(url, {waitUntil:'load', timeout:30000});
          await assertLanded(pg);
          await pg.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
          if(isPlain && PLANT){
            // plant a known-bad hero meta, per the 11-16 rule: watch it fire
            await pg.evaluate(()=>{
              // must be an element with direct text of its own, or the
              // collector never sees it and the plant reports n/a
              for(const el of document.querySelectorAll('.hero-meta,.card-dek,p')){
                if(Array.from(el.childNodes).some(n=>n.nodeType===3&&n.textContent.trim())){
                  el.style.setProperty('color','#d9d9d4','important');
                  el.dataset.planted='1'; return;
                }
              }
            });
          }
          if(isPlain){
            const got = await pg.evaluate(()=>{
              const res=[];
              for(const el of document.querySelectorAll('*')){
                // checkVisibility, not display/visibility: it is the only test that
                // answers false for a node inside a closed <details>, whose rects
                // Chromium still reports and which are stale.
                if(!el.checkVisibility({checkVisibilityCSS:true, checkOpacity:true, contentVisibilityAuto:true})) continue;
                const cs=getComputedStyle(el);
                const texts=Array.from(el.childNodes).filter(n=>n.nodeType===3&&n.textContent.trim());
                if(!texts.length) continue;
                // One rect per line fragment of this element's OWN text nodes, and
                // never their bounding-box union. A union over the direct text of
                // `h3.card-title` spans the whole line and so swallows a nested
                // `<em>` that carries its own dark background; scoring that heading
                // against the em's background is the 2.55-on-.card-dek false finding
                // the 12-05 README blamed on a stray border pixel. The share rule
                // does not suppress it: the em held 18.5% of the masked pixels.
                const rects=[];
                for(const t of texts){
                  const r=document.createRange(); r.selectNodeContents(t);
                  for(const b of r.getClientRects()){
                    if(b.width<=0||b.height<=0) continue;
                    rects.push({x:Math.floor(b.left+scrollX), y:Math.floor(b.top+scrollY),
                                w:Math.ceil(b.width), h:Math.ceil(b.height)});
                  }
                }
                if(!rects.length) continue;
                const m=cs.color.match(/[\d.]+/g); if(!m) continue;
                const a=m.length>3?parseFloat(m[3]):1;
                res.push({tag:el.tagName, cls:String(el.className||'').slice(0,60),
                  rects,
                  color:[+m[0],+m[1],+m[2]], alpha:a,
                  fs:parseFloat(cs.fontSize), fw:cs.fontWeight,
                  planted: el.dataset.planted==='1',
                  text:el.textContent.trim().slice(0,40)});
              }
              return res;
            });
            els.push(...got);
          }
        }
        const [imgA, imgB] = await Promise.all([
          pPlain.screenshot({fullPage:true}).then(b=>PNG.sync.read(b)),
          pNoink.screenshot({fullPage:true}).then(b=>PNG.sync.read(b)),
        ]);
        out.pageWidths++;
        const W = Math.min(imgA.width, imgB.width), H = Math.min(imgA.height, imgB.height);

        for(const e of els){
          out.elements++;
          const counts = new Map();
          let masked = 0;
          for(const rc of e.rects){
            const yEnd = Math.min(rc.y+rc.h, H), xEnd = Math.min(rc.x+rc.w, W);
            for(let y=Math.max(0,rc.y); y<yEnd; y++){
              for(let x=Math.max(0,rc.x); x<xEnd; x++){
                const i = (W*y + x) << 2;
                const d = Math.abs(imgA.data[i]-imgB.data[i])
                        + Math.abs(imgA.data[i+1]-imgB.data[i+1])
                        + Math.abs(imgA.data[i+2]-imgB.data[i+2]);
                if(d <= DIFF) continue;
                masked++;
                const k = (imgB.data[i]<<16)|(imgB.data[i+1]<<8)|imgB.data[i+2];
                counts.set(k, (counts.get(k)||0)+1);
              }
            }
          }
          if(masked === 0){ out.unmeasured++; continue; }
          out.measured++;
          const need = floorFor(e.fs, e.fw);
          let worst = Infinity, worstBg = null;
          for(const [k,n] of counts){
            if(n/masked < MIN_SHARE) continue;
            const bg = [(k>>16)&255,(k>>8)&255,k&255];
            const r = ratio(e.color, bg);
            if(r < worst){ worst = r; worstBg = bg; }
          }
          if(worst === Infinity) continue; // no background held MIN_SHARE
          const rec = {page:f, w, tag:e.tag, cls:e.cls, fs:e.fs, fw:e.fw,
                       color:e.color, bg:worstBg, ratio:+worst.toFixed(2), need,
                       maskedPx:masked, text:e.text};
          if(e.planted) out.planted = rec;
          if(worst < need - 0.005) out.below.push(rec);
          out.worst.push(+worst.toFixed(2));
        }
      }
      out.pagesRead.push(f);
    }
    await ctxPlain.close(); await ctxNoink.close();
  }));
  await browser.close();
  out.worst.sort((a,b)=>a-b);
  out.lowestTen = out.worst.slice(0,10);
  delete out.worst;
  fs.writeFileSync('/home/claude/qa/out/contrast'+(PLANT?'-plant':'')+'.json', JSON.stringify(out,null,1));
  console.log('pageWidths',out.pageWidths,'pagesRead',out.pagesRead.length,
    'elements',out.elements,'measured',out.measured,'unmeasured',out.unmeasured,
    'below',out.below.length,'lowest',out.lowestTen.slice(0,5).join(','),
    'planted',out.planted?out.planted.ratio:'n/a');
}
run().catch(e=>{console.error(e);process.exit(1);});

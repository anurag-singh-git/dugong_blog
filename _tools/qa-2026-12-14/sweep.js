const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const { prepare, assertLanded } = require('./freeze');
const SITE = '/home/claude/qa/site';
const AXE = fs.readFileSync('/home/claude/qa/node_modules/axe-core/axe.min.js','utf8');

const pages = fs.readdirSync(SITE).filter(f=>f.endsWith('.html'))
  .filter(f=>!fs.readFileSync(path.join(SITE,f),'utf8').includes('http-equiv="refresh"')).sort();

const WIDTHS = [320,360,375,390,768,1280];
const AXE_WIDTHS = new Set([375,1280]);
const mode = process.argv[2] || 'plain';

async function run(){
  const browser = await chromium.launch();
  const results = {axe:[], layout:[], tiny:[], targets:[], console:[], pageerr:[], freezeChecks:0};
  const chunks = 4;
  const buckets = Array.from({length:chunks},()=>[]);
  pages.forEach((p,i)=>buckets[i%chunks].push(p));

  await Promise.all(buckets.map(async (bucket) => {
    const ctx = await browser.newContext();
    await prepare(ctx, {mode, freeze:true});
    const page = await ctx.newPage();
    page.on('console', m=>{ if(m.type()==='error') results.console.push({page:page.url().split('/').pop(), text:m.text().slice(0,300)}); });
    page.on('pageerror', e=>{ results.pageerr.push({page:page.url().split('/').pop(), text:String(e).slice(0,300)}); });

    for(const f of bucket){
      for(const w of WIDTHS){
        await page.setViewportSize({width:w, height:900});
        try{ await page.goto('file://'+path.join(SITE,f), {waitUntil:'load', timeout:25000}); }
        catch(e){ results.pageerr.push({page:f, text:'NAV '+e.message.slice(0,150)}); continue; }
        await assertLanded(page); results.freezeChecks++;
        await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));

        const m = await page.evaluate((w)=>{
          const out={overflow:null, clipped:[], tiny:[], targets:[], wide:[]};
          const de=document.documentElement;
          if(de.scrollWidth > w+1) out.overflow={scrollWidth:de.scrollWidth, vw:w};
          for(const el of document.querySelectorAll('*')){
            const cs=getComputedStyle(el);
            if(cs.display==='none'||cs.visibility==='hidden') continue;
            const r=el.getBoundingClientRect();
            if(r.width===0&&r.height===0) continue;
            const hasText = el.childNodes.length && Array.from(el.childNodes).some(n=>n.nodeType===3&&n.textContent.trim());
            if(hasText){
              const fsz=parseFloat(cs.fontSize);
              if(fsz<12) out.tiny.push({tag:el.tagName, cls:String(el.className||'').slice(0,60), fs:fsz, text:el.textContent.trim().slice(0,50)});
              const ovH=cs.overflowX!=='visible', ovV=cs.overflowY!=='visible';
              if((ovH && el.scrollWidth > el.clientWidth+1 && cs.textOverflow!=='ellipsis' && cs.overflowX!=='auto' && cs.overflowX!=='scroll') ||
                 (ovV && el.scrollHeight > el.clientHeight+1 && cs.overflowY!=='auto' && cs.overflowY!=='scroll' && cs.webkitLineClamp==='none'))
                out.clipped.push({tag:el.tagName, cls:String(el.className||'').slice(0,60), sw:el.scrollWidth, cw:el.clientWidth, sh:el.scrollHeight, ch:el.clientHeight, text:el.textContent.trim().slice(0,50)});
            }
            if(r.right > w+1 && cs.position!=='fixed' && out.wide.length<5)
              out.wide.push({tag:el.tagName, cls:String(el.className||'').slice(0,60), right:Math.round(r.right)});
          }
          for(const el of document.querySelectorAll('a[href],button,input,select,textarea,[tabindex]')){
            const cs=getComputedStyle(el); if(cs.display==='none'||cs.visibility==='hidden') continue;
            const r=el.getBoundingClientRect(); if(r.width===0&&r.height===0) continue;
            if(r.width<24||r.height<24) out.targets.push({tag:el.tagName, cls:String(el.className||'').slice(0,60), w:Math.round(r.width), h:Math.round(r.height), bare: el.tagName==='A' && !el.className, text:el.textContent.trim().slice(0,40)});
          }
          return out;
        }, w);
        if(m.overflow) results.layout.push({page:f,w,...m.overflow, wide:m.wide.slice(0,3)});
        for(const c of m.clipped) results.layout.push({page:f,w,clipped:c});
        for(const t of m.tiny) results.tiny.push({page:f,w,...t});
        // WCAG 2.5.8 is assessed at default styling only (README 11-24)
        if(mode!=='spacing') for(const t of m.targets) results.targets.push({page:f,w,...t});

        if(mode!=='spacing' && AXE_WIDTHS.has(w)){
          await page.addScriptTag({content:AXE});
          const r = await page.evaluate(()=>axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}}));
          for(const v of r.violations) results.axe.push({page:f,w,id:v.id,impact:v.impact,nodes:v.nodes.length,sample:v.nodes.slice(0,2).map(n=>({t:n.target.join(' '), s:(n.failureSummary||'').slice(0,220)}))});
        }
      }
    }
    await ctx.close();
  }));
  await browser.close();
  fs.writeFileSync(`/home/claude/qa/out/sweep-${mode}.json`, JSON.stringify(results,null,1));
  console.log('mode',mode,'pages',pages.length,'freezeAsserts',results.freezeChecks,
    'axe',results.axe.length,'layout',results.layout.length,'tiny',results.tiny.length,
    'targets',results.targets.length,'console',results.console.length,'pageerr',results.pageerr.length);
}
run().catch(e=>{console.error(e);process.exit(1);});

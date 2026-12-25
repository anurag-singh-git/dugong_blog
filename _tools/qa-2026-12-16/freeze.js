// The site has four animation families (README 11-22, 11-24, 11-26).
// A freeze that changes nothing has not been applied, so the style element
// carries an id and every harness asserts the id is present before measuring.
const FREEZE_ID = 'qa-freeze-2026-11-29';
const FREEZE = `
*,*::before,*::after{animation:none!important;transition:none!important;animation-duration:0s!important;transition-duration:0s!important;}
.reveal{opacity:1!important;transform:none!important;}
.view.active.home .hero > *{opacity:1!important;transform:none!important;}
.ticker-track{transform:none!important;}
.dot{opacity:1!important;transform:none!important;}
`;
const SPACING = `
*{line-height:1.5!important;letter-spacing:0.12em!important;word-spacing:0.16em!important;}
p{margin-bottom:2em!important;}
`;
// Removes glyph ink only. Backgrounds, borders, shadows and images stay, so a
// pixel that differs between the plain and the no-ink render is a glyph pixel
// and the no-ink render shows what is painted behind it.
const NOINK = `
*,*::before,*::after{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;}
`;
// A closed <details> is not laid out, but Chromium still answers
// getComputedStyle().display with 'block' and getClientRects() with a STALE
// rect, so a sweep that trusts those measures the element against whatever
// pixels another element is painting at those coordinates. On index.html that
// put h3.card-title on top of the author avatar and scored a 1.00. Opening
// every <details> is also the honest reading: a reader can open them, so the
// 58.8% of this site's text that lives inside them (README) has to meet the
// same bar as the rest. Opened in BOTH renders, so the control still holds.
const OPEN_DETAILS = true;
async function prepare(ctx, {mode='plain', freeze=true, openDetails=OPEN_DETAILS} = {}){
  await ctx.addInitScript(({freeze, spacing, noink, mode, id, on, openDetails})=>{
    const add=()=>{
      const s=document.createElement('style');
      s.id=id;
      s.textContent=(on?freeze:'')+(mode==='spacing'?spacing:'')+(mode==='noink'?noink:'');
      document.documentElement.appendChild(s);
    };
    // documentElement is null at init-script time on some navigations (README 11-26)
    if(document.documentElement) add(); else document.addEventListener('DOMContentLoaded',add);
    if(openDetails){
      const open=()=>document.querySelectorAll('details').forEach(d=>d.open=true);
      document.addEventListener('DOMContentLoaded',open);
      window.addEventListener('load',open);
    }
  },{freeze:FREEZE, spacing:SPACING, noink:NOINK, mode, id:FREEZE_ID, on:freeze, openDetails});
  await ctx.route('**://fonts.googleapis.com/**', r=>r.abort());
  await ctx.route('**://fonts.gstatic.com/**', r=>r.abort());
}
async function assertLanded(page){
  const r = await page.evaluate((id)=>{
    const el=document.getElementById(id);
    return {styled: !!el && el.textContent.length>0,
            closed: document.querySelectorAll('details:not([open])').length};
  }, FREEZE_ID);
  if(!r.styled) throw new Error('FREEZE DID NOT LAND on '+page.url());
  if(r.closed) throw new Error('DETAILS STILL CLOSED ('+r.closed+') on '+page.url());
}
module.exports = {FREEZE, SPACING, NOINK, FREEZE_ID, prepare, assertLanded};

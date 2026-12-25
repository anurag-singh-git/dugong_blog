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
async function prepare(ctx, {mode='plain', freeze=true} = {}){
  await ctx.addInitScript(({freeze, spacing, mode, id, on})=>{
    const add=()=>{
      const s=document.createElement('style');
      s.id=id;
      s.textContent=(on?freeze:'')+(mode==='spacing'?spacing:'');
      document.documentElement.appendChild(s);
    };
    // documentElement is null at init-script time on some navigations (README 11-26)
    if(document.documentElement) add(); else document.addEventListener('DOMContentLoaded',add);
  },{freeze:FREEZE, spacing:SPACING, mode, id:FREEZE_ID, on:freeze});
  await ctx.route('**://fonts.googleapis.com/**', r=>r.abort());
  await ctx.route('**://fonts.gstatic.com/**', r=>r.abort());
}
async function assertLanded(page){
  const ok = await page.evaluate((id)=>!!document.getElementById(id), FREEZE_ID);
  if(!ok) throw new Error('FREEZE DID NOT LAND on '+page.url());
}
module.exports = {FREEZE, SPACING, FREEZE_ID, prepare, assertLanded};

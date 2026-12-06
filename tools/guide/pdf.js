const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [src, out, label] of [['fr','plan-reponse-incident-pme.pdf','Plan de réponse à incident pour PME'],['en','incident-response-plan-smb.pdf','Incident Response Plan for Small Businesses']]) {
    const p = await b.newPage();
    await p.goto('file:///tmp/pdfgen/'+src+'.html'); await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path:'/tmp/pdfgen/'+out, format:'Letter', printBackground:true, preferCSSPageSize:true, displayHeaderFooter:true, headerTemplate:'<span></span>',
      footerTemplate:`<div style="width:100%;font-size:7.5pt;font-family:monospace;color:#6B7684;padding:0 0.7in;display:flex;justify-content:space-between"><span>DFIR Consulting · ${label}</span><span>consulting-dfir.com · <span class="pageNumber"></span>/<span class="totalPages"></span></span></div>` });
  }
  await b.close();
})();

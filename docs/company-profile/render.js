const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2]+'/profile.html',{waitUntil:'networkidle'});
await p.pdf({path:process.argv[2]+'/Polysocial-Company-Profile.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});
await b.close();})();

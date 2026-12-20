const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [n,w,h] of [['s1',1080,1080],['s2',1080,1080],['s3',1080,1080],['p21',1080,1080],['p21_story',1080,1920],['s1_story',1080,1920]]){
const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.waitForTimeout(400);await p.screenshot({path:n+'.png'});await p.close();}
await b.close();})();

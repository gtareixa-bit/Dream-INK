const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const dir=path.join(__dirname,'_html');const out=process.argv[2]||'out';
for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.html'))){const n=f.replace('.html','');const lang=n.slice(-2);const post=n.startsWith('post-');
const pg=await b.newPage({viewport:{width:1080,height:post?1440:1920}});await pg.goto('file://'+path.join(dir,f));await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(250);
const d=path.join(__dirname,out,lang);fs.mkdirSync(d,{recursive:true});await pg.screenshot({path:path.join(d,n+'.jpg'),type:'jpeg',quality:93});await pg.close()}
await b.close()})();

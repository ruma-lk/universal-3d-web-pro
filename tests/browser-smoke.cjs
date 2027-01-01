// Run after building all templates: node tests/browser-smoke.cjs
// Install Playwright locally or provide NODE_PATH; set CHROMIUM_PATH for system Chromium.
const { chromium } = require('playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
const fs=require('node:fs');
const http=require('node:http');
const root=path.resolve(__dirname,'../skills/universal-3d-web-pro/assets/templates');
const mime={'.html':'text/html','.js':'text/javascript','.css':'text/css'};
const server=http.createServer((req,res)=>{
 const url=new URL(req.url,'http://localhost');let target=path.resolve(root,'.'+url.pathname);
 if(!target.startsWith(root+path.sep)){res.writeHead(400).end();return}
 if(fs.existsSync(target)&&fs.statSync(target).isDirectory())target=path.join(target,'index.html');
 if(!fs.existsSync(target)){res.writeHead(404).end();return}
 res.writeHead(200,{'Content-Type':mime[path.extname(target)]||'application/octet-stream'});fs.createReadStream(target).pipe(res)
});
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM_PATH||undefined,headless:true,args:['--no-sandbox','--disable-dev-shm-usage','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 try{
 const base='http://127.0.0.1:'+server.address().port;
 for(const template of ['threejs','r3f','babylon','native']){
  const page=await browser.newPage({viewport:{width:1000,height:720},reducedMotion:'reduce'});
  const errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto(base+'/'+template+'/dist/');
  await page.locator('canvas').waitFor({timeout:20000});
  if(template!=='native'){
   const before=await page.locator('canvas').screenshot();
   await page.getByRole('button',{name:'Rotate right'}).click();
   await page.waitForTimeout(200);
   const after=await page.locator('canvas').screenshot();
   assert(!before.equals(after),template+': rotation did not change image');
  }
  await page.setViewportSize({width:390,height:844});
  await page.waitForTimeout(200);
  assert(await page.locator('canvas').isVisible(),template+': mobile canvas absent');
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true,template+': horizontal overflow');
  assert.deepEqual(errors,[],template+' browser page errors');
  console.log('PASS browser smoke:',template, 'desktop/mobile viewport'+(template==='native'?' '+await page.locator('#status').innerText():' rotation'));
  await page.close();
 }
 // Force both backend probes to fail without touching browser security settings.
 const p=await browser.newPage();
 await p.addInitScript(()=>{Object.defineProperty(navigator,'gpu',{value:undefined});HTMLCanvasElement.prototype.getContext=()=>null});
 await p.goto(base+'/native/dist/');
 await p.getByText('HTML fallback',{exact:true}).waitFor();console.log('PASS forced HTML fallback');
 await p.close();
 } finally{await browser.close();server.close()}
})().catch(e=>{console.error(e);server.close();process.exitCode=1});

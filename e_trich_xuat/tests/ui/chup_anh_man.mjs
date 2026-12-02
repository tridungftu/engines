// Chrome headless + CDP loopback; HTTP giả chỉ phục vụ tệp DEMO và tài nguyên gói.
import {spawn} from 'node:child_process';
import {createServer} from 'node:http';
import {readFile,writeFile,mkdir,readdir} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {resolve,extname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {setTimeout as cho} from 'node:timers/promises';
import {dich} from './dung_anh_man.mjs';

const duocPhep=new Map();
for(const ten of ['index.js','cau_hinh.js','quan_tri.css'])
  duocPhep.set('/ui/'+ten,new URL('../../goi/e_trich_xuat/ui/'+ten,import.meta.url));
for(const ten of ['index.html','demo.js','khung.css'])duocPhep.set('/'+ten,new URL(ten,dich));
const mime={'.html':'text/html','.js':'text/javascript','.css':'text/css'};
const server=createServer(async(req,res)=>{
  try {
    const url=duocPhep.get(req.url);
    if(!url){res.writeHead(404).end();return;}
    res.writeHead(200,{'Content-Type':mime[extname(fileURLToPath(url))]+'; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'});
    res.end(await readFile(url));
  } catch {res.writeHead(500).end();}
});
await new Promise(ok=>server.listen(0,'127.0.0.1',ok));
const profile=resolve('.pytest-tmp-chrome-man',String(Date.now()));
await mkdir(profile,{recursive:true});
const chrome=spawn(process.env.UI_CHROME || (process.platform === 'win32'
  ? resolve(process.env.ProgramFiles, 'Google/Chrome/Application/chrome.exe') : 'google-chrome'),[
  '--headless','--disable-gpu','--disable-background-networking','--no-first-run','--no-default-browser-check',
  '--disable-extensions','--disable-component-update','--disable-crash-reporter','--disable-breakpad','--no-sandbox',
  '--force-device-scale-factor=1',
  '--user-data-dir='+profile,'--remote-debugging-address=127.0.0.1','--remote-debugging-port=0','about:blank',
],{windowsHide:true,stdio:'ignore'});
let ws;
try {
  let port;
  for(let i=0;i<150;i++){
    try{port=(await readFile(resolve(profile,'DevToolsActivePort'),'utf8')).split('\n')[0];break;}catch{await cho(100);}
  }
  if(!port)throw Error('Chrome chưa mở cổng kiểm ảnh loopback.');
  const tabs=await(await fetch('http://127.0.0.1:'+port+'/json')).json();
  ws=new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl);
  await new Promise((ok,loi)=>{ws.addEventListener('open',ok,{once:true});ws.addEventListener('error',loi,{once:true});});
  let dem=0;const dangCho=new Map(),loiMan=[];
  ws.addEventListener('message',ev=>{
    const kq=JSON.parse(ev.data),p=dangCho.get(kq.id);
    if(kq.method==='Runtime.exceptionThrown')loiMan.push(kq.params.exceptionDetails.text);
    if(p){dangCho.delete(kq.id);kq.error?p.reject(Error(kq.error.message)):p.resolve(kq.result);}
  });
  const goi=(method,params={})=>new Promise((resolve,reject)=>{const id=++dem;dangCho.set(id,{resolve,reject});ws.send(JSON.stringify({id,method,params}));});
  await goi('Page.enable');await goi('Runtime.enable');
  const url='http://127.0.0.1:'+server.address().port+'/index.html';
  for(const [ten,width,height,hash] of [
    ['MAN-rong',1240,720,''],['MAN-hep',390,800,''],
    ['MAN-xung-dot',1240,720,'#xung-dot'],['MAN-chua-cau-hinh',390,800,'#chua-cau-hinh'],
    ['MAN-loi-doc',390,800,'#loi-doc'],
  ]){
    await goi('Page.navigate',{url:'about:blank'});
    await goi('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:false,screenWidth:width,screenHeight:height});
    await goi('Page.navigate',{url:url+hash});
    let dat=false;
    for(let i=0;i<100;i++){
      const kq=await goi('Runtime.evaluate',{expression:"document.body?.dataset.kiem === 'dat'",returnByValue:true});
      if(kq.result.value){dat=true;break;}await cho(50);
    }
    if(!dat||loiMan.length)throw Error('Màn '+ten+' chưa đạt kiểm DOM/CSP: '+loiMan.join(', '));
    const {cssContentSize:size}=await goi('Page.getLayoutMetrics');
    if(size.width>width)throw Error('Màn tràn ngang.');
    const png=await goi('Page.captureScreenshot',{format:'png',captureBeyondViewport:true,clip:{x:0,y:0,width,height:Math.ceil(size.height),scale:1}});
    await writeFile(new URL(ten+'.png',dich),Buffer.from(png.data,'base64'));
    console.log('[ĐẠT] '+ten+': '+width+'×'+Math.ceil(size.height)+'; không tràn ngang, CSP không script/style nhúng.');
  }
  // Kiểm vòng dọn trên trình duyệt thật, gồm signal và gốc DOM.
  const don=await goi('Runtime.evaluate',{expression:'(dungDemo(),document.querySelector("main").childElementCount)',returnByValue:true});
  if(don.result.value!==0)throw Error('Điểm vào chưa dọn DOM khi rời màn.');
  await goi('Browser.close');
} finally {
  if(ws)ws.close();chrome.kill();await new Promise(ok=>server.close(ok));
}
// Kiểm kê bằng chứng ghi sau cùng, không bao gồm chính kiểm kê.
const tep=[];
for(const ten of (await readdir(dich)).filter(t=>/\.(png|html|js|css)$/.test(t)).sort()){
  const raw=await readFile(new URL(ten,dich));
  tep.push({duong_dan:ten,bytes:raw.length,sha256:createHash('sha256').update(raw).digest('hex')});
}
const phieu=JSON.parse(await readFile(new URL('../../goi/e_trich_xuat/engine.json',import.meta.url),'utf8'));
await writeFile(new URL('kiem_ke.json',dich),JSON.stringify({ma:phieu.ma,phien_ban:phieu.phien_ban,la_demo:true,tep},null,2)+'\n','utf8');

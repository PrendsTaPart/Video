// Usage : node rendu.js <dossier app> <v|h> <sortie.mp4> [--images t1,t2,... | --mini t | --debut couverture.jpg (0,4 s de couverture au début)]
const {chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs'),path=require('path');
(async()=>{const [,,dir,F,sortie,opt,ts]=process.argv;const d=JSON.parse(fs.readFileSync(dir+'/data.json'));
const [W,H]=F=='v'?[1080,1920]:[1920,1080];const b=await chromium.launch({args:['--allow-file-access-from-files','--disable-gpu','--force-color-profile=srgb']});
const pg=await b.newPage({viewport:{width:W,height:H}});pg.on('pageerror',e=>{console.error('ERREUR',e.message);process.exitCode=1});
await pg.goto('file://'+path.join(__dirname,process.env.PAGE||'page.html'));await pg.evaluate(([d,F,B])=>init(d,F,B),[d,F,'file://'+path.resolve(dir)]);
const c=await pg.context().newCDPSession(pg);const shot=async(q=95)=>Buffer.from((await c.send('Page.captureScreenshot',{format:'jpeg',quality:q,optimizeForSpeed:true})).data,'base64');
if(opt=='--images'){for(const t of ts.split(',')){await pg.evaluate(t=>render(t),+t);fs.writeFileSync(`${sortie}_${(+t).toFixed(1).padStart(4,'0')}.jpg`,await shot(90))}await b.close();return}
if(opt=='--mini'){await pg.evaluate(t=>mini(t),+ts);fs.writeFileSync(sortie,await shot(97));await b.close();return}
const deb=opt=='--debut'?fs.readFileSync(ts):null;const n=Math.round(d.duree*d.fps);const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r',String(d.fps),'-i','-','-i',dir+'/son.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','20','-threads','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-ar','48000','-ac','2','-t',String(d.duree),'-movflags','+faststart',sortie],{stdio:['pipe','inherit','inherit']});
const t0=Date.now();for(let i=0;i<n;i++){if(deb&&i<12){if(!ff.stdin.write(deb))await new Promise(r=>ff.stdin.once('drain',r));continue}await pg.evaluate(t=>render(t),i/d.fps);const im=await shot();if(!ff.stdin.write(im))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise((r,j)=>ff.on('close',x=>x?j(new Error('ffmpeg '+x)):r()));await b.close();console.log(path.basename(dir),F,n+' images',((Date.now()-t0)/1000).toFixed(0)+' s')})().catch(e=>{console.error(e);process.exit(1)});

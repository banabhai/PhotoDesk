// Builds a signed update file for Photo Desk.
// Usage: node make-update.js <page.html> <outDir>
// The app field keeps the original id so copies installed before 3.0 still accept updates.
const {webcrypto:c}=require("crypto");const fs=require("fs");const path=require("path");
(async()=>{
  const [src,out]=process.argv.slice(2);const html=fs.readFileSync(src,"utf8");
  const version=+html.match(/const APP_VERSION=(\d+)[;,]/)[1];
  const entry=html.match(new RegExp('\\['+version+',"([0-9-]+)","([^"]*)","((?:[^"\\\\]|\\\\.)*)"(?:,"([^"]*)")?\\]'));
  const date=entry?entry[1]:new Date().toISOString().slice(0,10);
  const jwk=JSON.parse(fs.readFileSync(path.join(__dirname,"signing-key-private.jwk.json"),"utf8"));
  const key=await c.subtle.importKey("jwk",jwk,{name:"ECDSA",namedCurve:"P-256"},false,["sign"]);
  const data=new TextEncoder().encode(version+"\n"+date+"\n"+html);
  const sig=Buffer.from(await c.subtle.sign({name:"ECDSA",hash:"SHA-256"},key,data)).toString("base64");
  const name=entry&&entry[4]?entry[4]:"build "+version;
  const u={app:"Meal Photo Renamer",kind:"update",version,name,date,title:entry?entry[2]:"",notes:entry?JSON.parse('"'+entry[3]+'"'):"",html,sig};
  const fn=path.join(out,`Photo Desk update ${entry&&entry[4]?entry[4]:"v"+version}.mprupdate`);fs.writeFileSync(fn,JSON.stringify(u));console.log(fn,fs.statSync(fn).size);
})();

import fs from 'node:fs';
import path from 'node:path';
import {validateData} from './src/core.mjs';
const read=n=>fs.readFileSync(n,'utf8'),data=n=>JSON.parse(read(`data/${n}.json`));
const questions=data('questions'),traits=data('traits'),story=data('story');validateData(questions,traits,story);const images=Object.fromEntries(traits.map(t=>[t.id,'data:image/webp;base64,'+fs.readFileSync(t.asset).toString('base64')]));
const html=read('src/index.html').replace('/* CSS */',()=>read('src/style.css')).replace('/* DATA */',()=>`const DATA=${JSON.stringify({questions,traits,story,images}).replace(/</g,'\\u003c')};`).replace('/* CORE */',()=>read('src/core.mjs').replace(/^export /gm,'')).replace('/* APP */',()=>read('src/app.js'));
fs.mkdirSync('dist',{recursive:true});fs.writeFileSync('dist/index.html',html);fs.writeFileSync('index.html',html);console.log('Built dist/index.html',Buffer.byteLength(html),'bytes');

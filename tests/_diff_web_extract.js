// 差分测试（开发期）：把官方网页版（LX-12 v3 单文件 HTML）的计分逻辑抽出来跑，
// 与 Python 引擎对比同一组答案的结果。
// Differential test: extract scoring from the canonical HTML app, compare with lx12.py.
//
// 用法 / usage:
//   node tests/_diff_web_extract.js "C:/path/to/index.html"
// 产出 / output: tests/_tmp/lx12_web_results.json
const fs = require('fs');
const path = require('path');

const htmlPath = process.argv[2];
if (!htmlPath) { console.error('usage: node _diff_web_extract.js <index.html>'); process.exit(1); }
const html = fs.readFileSync(htmlPath, 'utf8');

const start = html.indexOf('const ZODIAC=');
const end = html.indexOf('function finish()');
if (start < 0 || end < 0) { console.error('extract failed (ZODIAC block not found)'); process.exit(1); }
const src = html.slice(start, end);

const tmpDir = path.join(__dirname, '_tmp');
fs.mkdirSync(tmpDir, { recursive: true });
const modPath = path.join(tmpDir, '_web_mod.js');

// 最小 DOM 桩：被抽取的代码段里只有函数定义会执行，桩是保险
const shim = `
const __stub=()=>({style:{},classList:{add(){},remove(){},contains(){return false}},addEventListener(){},
  textContent:"",innerHTML:"",appendChild(){},querySelector:()=>null,getContext:()=>null});
if(typeof globalThis.document==="undefined")globalThis.document={getElementById:__stub,querySelector:__stub,addEventListener(){},createElement:__stub};
if(typeof globalThis.window==="undefined")globalThis.window={addEventListener(){},location:{href:""},matchMedia:()=>({matches:false})};
if(typeof globalThis.navigator==="undefined")globalThis.navigator={};
if(typeof globalThis.localStorage==="undefined")globalThis.localStorage={getItem:()=>null,setItem(){}};
`;
fs.writeFileSync(modPath, shim + src + '\nmodule.exports={computeResult,QUESTIONS,ZODIAC,ORDER,TRAD,yearToZodiac};', 'utf8');
const W = require(modPath);

const N = parseInt(process.argv[3] || '500', 10);
let seed = 20261126;
function rnd() {                       // 32 位 LCG，避免双精度溢出
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return seed / 4294967296;
}
const cases = [];
for (let n = 0; n < N; n++) {
  const ans = [];
  for (let i = 0; i < 12; i++) ans.push({ choice: 'ABC'[Math.floor(rnd() * 3)], likert: 1 + Math.floor(rnd() * 5) });
  cases.push(ans);
}
cases.push(new Array(12).fill({ choice: 'A', likert: 5 }));
cases.push(new Array(12).fill({ choice: 'C', likert: 5 }));
cases.push(new Array(12).fill({ choice: 'B', likert: 3 }));
cases.push(new Array(12).fill({ choice: 'B', likert: 1 }));

const out = cases.map(ans => {
  const r = W.computeResult(ans);
  return {
    ans: ans.map(a => a.choice + a.likert).join(' '),
    code: r.code,
    top: r.top.key,
    en: r.en, so: r.so, de: r.de,
    ranking: r.ranking.slice(0, 6).map(x => [x.key, x.total]),
  };
});
const outPath = path.join(tmpDir, 'lx12_web_results.json');
fs.writeFileSync(outPath, JSON.stringify(out), 'utf8');
console.log('web cases:', out.length, '| wrote', outPath);
console.log('sample:', JSON.stringify(out[0]));

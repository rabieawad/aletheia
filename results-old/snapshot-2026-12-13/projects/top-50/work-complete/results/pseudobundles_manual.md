# Pseudo-bundles made by hand (not with Aletheia's preprocessor)

Same outer format as Aletheia (`module([ (function(_$__e){…}), … ])`, then swc minify), with two changes that fix what empties Aletheia's pseudo-bundles:

1. **Exports are kept.** They become assignments (`export const x = …` → `const x = …; _$__e.exports.x = x`; `export {a as B}` → `_$__e.exports.B = a`; `export default` → `_$__e.exports.default =`). Code that is exported is therefore *used*, and the minifier can't delete it as dead code. (Aletheia's `rewriteImports()` deletes the export, so the minifier deletes the code.)
2. **Relative imports and re-exports are followed.** `import … from './chunk-X.js'` / `export … from './x'` become `require('./…')`, and that file is packed too. Other packages stay `require(...)` and are not packed, as in Aletheia.

Fingerprints counted with dolospy, k = 27, w = 15 (Aletheia's settings).

| Version | Aletheia: chars | Aletheia: fingerprints | Hand-made: files | Hand-made: chars (minified) | Hand-made: fingerprints |
|---|---|---|---|---|---|
| @algolia/requester-browser-xhr@5.65.1 | 28 | 0 | 1 | 928 | **37** |
| @trendyol/baklava-icons@1.4.0 | 28 | 0 | 1 | 10,604 | **13** |
| add-to-calendar-button@1.4.0 | 28 | 0 | 1 | 19,815 | **330** |
| @scandit/web-datacapture-barcode@7.0.0 | 28 | 0 | 87 | 283,931 | **3,492** |
| mermaid@10.9.4 | 62 | 0 | 2 | 141,442 | **3,013** |
| @babel/runtime@7.5.4 | 73 | 0 | 1 | 69 | **0** |

Not rebuilt: @types/react 16.8.10, lit-html 0.2.0, zod 1.0.1 and dayjs 1.0.0 contain no JavaScript at all (only `.d.ts`/`.ts` or nothing), so their empty pseudo-bundle is correct.

## @algolia/requester-browser-xhr@5.65.1

The module's code is kept: `export{c as createXhrRequester}` becomes `_$__e.exports.createXhrRequester=c`, so the minifier must keep `c` and `d`.

**Before minify** (992 chars):

```js
module([(function(_$__e){
function d(r){let t={};for(let o of r.trim().split(/[\r\n]+/)){let e=o.indexOf(": ");e>0&&(t[o.slice(0,e).toLowerCase()]=o.slice(e+2))}return t}function c(){function r(t){return new Promise(o=>{let e=new XMLHttpRequest;e.open(t.method,t.url,!0),Object.keys(t.headers).forEach(n=>e.setRequestHeader(n,t.headers[n]));let u=(n,a)=>setTimeout(()=>{e.abort(),o({status:0,content:a,isTimedOut:!0})},n),i=u(t.connectTimeout,"Connection timeout"),s;e.onreadystatechange=()=>{e.readyState>e.OPENED&&s===void 0&&(clearTimeout(i),s=u(t.responseTimeout,"Socket timeout"))},e.onerror=()=>{e.status===0&&(clearTimeout(i),clearTimeout(s),o({content:e.responseText||"Network request failed",status:e.status,isTimedOut:!1}))},e.onload=()=>{clearTimeout(i),clearTimeout(s),o({content:e.responseText,headers:d(e.getAllResponseHeaders()),status:e.status,isTimedOut:!1})},e.send(t.data)})}return{send:r}}_$__e.exports.createXhrRequester=c;
//# sourceMappingURL=requester.xhr.js.map

})])
```

**Minified** (928 chars, 37 fingerprints):

```js
module([function(e){e.exports.createXhrRequester=function(){return{send:function(e){return new Promise(t=>{let o=new XMLHttpRequest;o.open(e.method,e.url,!0),Object.keys(e.headers).forEach(t=>o.setRequestHeader(t,e.headers[t]));let s=(e,s)=>setTimeout(()=>{o.abort(),t({status:0,content:s,isTimedOut:!0})},e),r=s(e.connectTimeout,"Connection timeout"),n;o.onreadystatechange=()=>{o.readyState>o.OPENED&&void 0===n&&(clearTimeout(r),n=s(e.responseTimeout,"Socket timeout"))},o.onerror=()=>{0===o.status&&(clearTimeout(r),clearTimeout(n),t({content:o.responseText||"Network request failed",status:o.status,isTimedOut:!1}))},o.onload=()=>{clearTimeout(r),clearTimeout(n),t({content:o.responseText,headers:function(e){let t={};for(let o of e.trim().split(/[\r\n]+/)){let e=o.indexOf(": ");e>0&&(t[o.slice(0,e).toLowerCase()]=o.slice(e+2))}return t}(o.getAllResponseHeaders()),status:o.status,isTimedOut:!1})},o.send(e.data)})}}}}]);
```

## @trendyol/baklava-icons@1.4.0

Both exported arrays are kept as `_$__e.exports.iconFileList` / `.iconList` / `.default`. It's data only (a list of strings), so it gives few distinct fingerprints: dolospy hashes token types, and `"…","…"` repeats.

**Before minify** (10,683 chars, start):

```js
module([(function(_$__e){
const iconFileList = ["icons/academy.svg","icons/account.svg","icons/add_note.svg","icons/add_part.svg","icons/add_photo.svg","icons/add_product.svg","icons/ai.svg","icons/ai_box.svg","icons/ai_image.svg","icons/ai_image_tshirt.svg","icons/alert.svg","icons/align.svg","icons/align_center.svg","icons/align_left.svg","icons/align_right.svg","icons/announcement.svg","icons/archive.svg","icons/arrangement.svg","icons/arrow_down.svg","icons/arrow_left.svg","icons/arrow_right.svg","icons/arrow_up.svg","icons/attach.svg","icons/award.svg","icons/back.svg","icons/back_fill.svg","icons/backnote.svg","icons/badge.svg","icons/barcode.svg","icons/bill.svg","icons/bold.svg","icons/book.svg","icons/box_back_arrow.svg","icons/box_check.svg","icons/browser.svg","icons/burger.svg","icons/calculator.svg","icons/calendar.svg","icons/calendar_coin.svg","icons/calendar_day.svg","icons/calendar_monthly.svg","icons/calendar_weekly.svg","icons/camera.svg","icons/camera_off.svg","icons/campaign.svg","icons/card.svg","icons/change.svg","icons/change_fill.svg","icons/chart.svg","icons/chatbot.svg","icons/check.svg","icons/check_fill.svg","icons/circle_percent.svg","icons/clock.svg",
/* … */
```

**Minified** (10,604 chars, 13 fingerprints, start and end):

```js
module([function(s){s.exports.default=["academy","account","add_note","add_part","add_photo","add_product","ai","ai_box","ai_image","ai_image_tshirt","alert","align","align_center","align_left","align_right","announcement","archive","arrangement","arrow_down","arrow_left","arrow_right","arrow_up","attach","award","back","back_fill","backnote","badge","barcode","bill","bold","book","box_back_arrow","box_check","browser","burger","calculator","calendar","calendar_coin","calendar_day","calendar_monthly","calendar_weekly","camera","camera_off","campaign","card","change","change_fill","chart","chatbot","check","check_fill","circle_percent","clock","close","close_fill","code","coin","compass","com
/* … */
,"icons/tape.svg","icons/target.svg","icons/ticket.svg","icons/translation.svg","icons/truck.svg","icons/turn_back.svg","icons/turn_back_fill.svg","icons/two_sided_arrow.svg","icons/underlined.svg","icons/unlock.svg","icons/up_arrow.svg","icons/upload.svg","icons/user_management.svg","icons/vacation_mode.svg","icons/very_happy.svg","icons/very_sad.svg","icons/wallet.svg","icons/warehouse.svg","icons/warning.svg","icons/winner.svg","icons/youtube.svg","icons/zoom_in.svg","icons/zoom_out.svg"]}]);
```

## add-to-calendar-button@1.4.0

The whole 31 KB library is kept, because `atcb_init` (and everything it calls) is exported.

**Before minify** (31,615 chars, start):

```js
module([(function(_$__e){
/**
 * ++++++++++++++++++++++
 * Add-to-Calendar Button
 * ++++++++++++++++++++++
 */
const atcbVersion = '1.4.0';
/* Creator: Jens Kuerschner (https://jenskuerschner.de)
 * Project: https://github.com/jekuer/add-to-calendar-button
 * License: MIT with “Commons Clause” License Condition v1.0
 * 
 */



// INITIALIZE THE SCRIPT AND FUNCTIONALITY
function atcb_init() {
  // let's get started
  console.log("add-to-calendar button initialized (version " + atcbVersion + ")");
  console.log ("See https://github.com/jekuer/add-to-calendar-button for details");
  // get all placeholders
  let atcButtons = document.querySelectorAll('.atcb');
  // if there are some, move on
  if (atcButtons.length > 0) {
    // get the amount of already initialized ones first
    let atcButtonsInitialized = document.querySelectorAll('.atcb_initialized');
    // generate the buttons one by one
    for (let i = 0; i < atcButtons.length; i++) {
      // skip already initialized ones
      if (atcButtons[i].classList.contains('atcb_initialized')) {
        continue;
      }
      let atcbConfig;
      // check if schema.org markup is present
      let schema = atcButtons[i].querySelecto
/* … */
```

**Minified** (19,815 chars, 330 fingerprints, start and end):

```js
module([function(e){function t(e){let t=new Date,n=t.getMonth()+1+"-"+t.getDate()+"-"+t.getFullYear(),a=(e=e.replace(/today/ig,n)).split("+"),l=a[0].split("-"),i=new Date(l[2],l[0]-1,l[1]);return null!=a[1]&&a[1]>0&&i.setDate(i.getDate()+parseInt(a[1])),(i.getMonth()+1<10?"0":"")+(i.getMonth()+1)+"-"+(10>i.getDate()?"0":"")+i.getDate()+"-"+i.getFullYear()}function n(){this.classList.contains("active")?l.call(this):a.call(this)}function a(){this.classList.add("active"),document.getElementById("atcb_list_"+this.dataset.atcbtn).style.display="block",document.getElementById("atcb_bgoverlay_"+this.dataset.atcbtn).style.display="block"}function l(){this.classList.remove("active"),document.getEleme
/* … */
focus()})(l),i()},!1)}});let h=document.createElement("div");h.id="atcb_bgoverlay_"+t,h.classList.add("atcb_bgoverlay"),h.style.display="none",e.appendChild(h),h.addEventListener("click",i,{passive:!0}),h.addEventListener("touchstart",i,{passive:!0}),h.addEventListener("mouseenter",i,!1),e.classList.remove("atcb"),e.classList.add("atcb_initialized"),l.inline?e.style.display="inline-block":e.style.display="block",console.log("add-to-calendar button #"+(t+1)+" created")}(e[d],d+l.length,r))}}}}]);
```

## @scandit/web-datacapture-barcode@7.0.0

The entry's 38 re-exports are followed: 87 files (the entry plus 86 of its 106 chunks) are packed. Imports of other packages (`@scandit/web-datacapture-core`) stay `require(...)` and are not packed, as in Aletheia.

**Before minify** (293,501 chars, start):

```js
module([(function(_$__e){
_$__e.exports.SparkScanView=require("./chunks/chunk-3EXZIU37.js").a;
_$__e.exports.SparkScanViewState=require("./chunks/chunk-L6IZLBEM.js").a;
_$__e.exports.SparkScanViewSettings=require("./chunks/chunk-4EGODYYJ.js").a;
_$__e.exports.SparkScanToastSettings=require("./chunks/chunk-BRRT6GC7.js").a;
_$__e.exports.SparkScanScanningBehavior=require("./chunks/chunk-IMYBB4ZA.js").a;
_$__e.exports.SparkScanScanningMode=require("./chunks/chunk-SZUPDKV5.js").a;_$__e.exports.SparkScanScanningModeDefault=require("./chunks/chunk-SZUPDKV5.js").b;_$__e.exports.SparkScanScanningModeTarget=require("./chunks/chunk-SZUPDKV5.js").c;
_$__e.exports.SparkScanSettings=require("./chunks/chunk-ZZQDT5ZB.js").a;
_$__e.exports.SparkScan=require("./chunks/chunk-VTHL2LZD.js").a;
_$__e.exports.SparkScanSession=require("./chunks/chunk-QHNNJFNX.js").a;
_$__e.exports.SparkScanBarcodeErrorFeedback=require("./chunks/chunk-PTJJ3JDE.js").b;_$__e.exports.SparkScanBarcodeFeedback=require("./chunks/chunk-PTJJ3JDE.js").a;_$__e.exports.SparkScanBarcodeSuccessFeedback=require("./chunks/chunk-PTJJ3JDE.js").c;
_$__e.exports.SparkScanPreviewBehavior=require("./chunks/chunk-DFK7AQTK.js").a;
_$__e.exports
/* … */
```

**Minified** (283,931 chars, 3,492 fingerprints, start and end):

```js
module([function(e){e.exports.SparkScanView=require("./chunks/chunk-3EXZIU37.js").a,e.exports.SparkScanViewState=require("./chunks/chunk-L6IZLBEM.js").a,e.exports.SparkScanViewSettings=require("./chunks/chunk-4EGODYYJ.js").a,e.exports.SparkScanToastSettings=require("./chunks/chunk-BRRT6GC7.js").a,e.exports.SparkScanScanningBehavior=require("./chunks/chunk-IMYBB4ZA.js").a,e.exports.SparkScanScanningMode=require("./chunks/chunk-SZUPDKV5.js").a,e.exports.SparkScanScanningModeDefault=require("./chunks/chunk-SZUPDKV5.js").b,e.exports.SparkScanScanningModeTarget=require("./chunks/chunk-SZUPDKV5.js").c,e.exports.SparkScanSettings=require("./chunks/chunk-ZZQDT5ZB.js").a,e.exports.SparkScan=require("
/* … */
    clip-rule="evenodd"
          d="M4.24076 8.34923C4.60018 7.9299 5.23148 7.88134 5.65081 8.24076L12 13.6829L18.3492 8.24076C18.7686 7.88134 19.3999 7.9299 19.7593 8.34923C20.1187 8.76855 20.0701 9.39985 19.6508 9.75927L12.6508 15.7593C12.2763 16.0803 11.7237 16.0803 11.3492 15.7593L4.34923 9.75927C3.9299 9.39985 3.88134 8.76855 4.24076 8.34923Z"
          fill="#3D4852"
          fill-opacity="0.8"
        />
      </svg>
    `}};a.tag="scandit-arrow-down-icon",a.register(),e.exports.a=a}]);
```

## mermaid@10.9.4

The entry `mermaid.core.mjs` plus the chunk it re-exports (`mermaid-ad1dc92f.js`, 238 KB). Diagram chunks that mermaid loads lazily with `import()` are not followed.

**Before minify** (239,607 chars, start):

```js
module([(function(_$__e){
require("ts-dedent");
var N=require("./mermaid-ad1dc92f.js").N;
require("dayjs");
require("@braintree/sanitize-url");
require("d3");
require("dompurify");
require("khroma");
require("lodash-es/memoize.js");
require("lodash-es/merge.js");
require("stylis");
require("lodash-es/isEmpty.js");
_$__e.exports.default=N;


})
,(function(_$__e){
var dedent=require("ts-dedent").dedent;
var dayjs=require("dayjs").default;
var sanitizeUrl=require("@braintree/sanitize-url").sanitizeUrl;
var select=require("d3").select,curveBasis=require("d3").curveBasis,curveBasisClosed=require("d3").curveBasisClosed,curveBasisOpen=require("d3").curveBasisOpen,curveBumpX=require("d3").curveBumpX,curveBumpY=require("d3").curveBumpY,curveBundle=require("d3").curveBundle,curveCardinalClosed=require("d3").curveCardinalClosed,curveCardinalOpen=require("d3").curveCardinalOpen,curveCardinal=require("d3").curveCardinal,curveCatmullRomClosed=require("d3").curveCatmullRomClosed,curveCatmullRomOpen=require("d3").curveCatmullRomOpen,curveCatmullRom=require("d3").curveCatmullRom,curveLinear=require("d3").curveLinear,curveLinearClosed=require("d3").curveLinearClosed,curveMonotoneX=require("d3").curv
/* … */
```

**Minified** (141,442 chars, 3,013 fingerprints, start and end):

```js
module([function(t){require("ts-dedent");var i=require("./mermaid-ad1dc92f.js").N;require("dayjs"),require("@braintree/sanitize-url"),require("d3"),require("dompurify"),require("khroma"),require("lodash-es/memoize.js"),require("lodash-es/merge.js"),require("stylis"),require("lodash-es/isEmpty.js"),t.exports.default=i},function(t){let i,e,r;var o=require("ts-dedent").dedent,a=require("dayjs").default,s=require("@braintree/sanitize-url").sanitizeUrl,l=require("d3").select,n=require("d3").curveBasis,h=require("d3").curveBasisClosed,c=require("d3").curveBasisOpen,d=require("d3").curveBumpX,u=require("d3").curveBumpY,g=require("d3").curveBundle,p=require("d3").curveCardinalClosed,C=require("d3").
/* … */
.f=tq,t.exports.g=iY,t.exports.h=tY,t.exports.i=iW,t.exports.j=tV,t.exports.k=tW,t.exports.l=R,t.exports.m=K,t.exports.n=tE,t.exports.o=ij,t.exports.p=t4,t.exports.q=iX,t.exports.r=to,t.exports.s=iV,t.exports.t=iZ,t.exports.u=tZ,t.exports.v=iH,t.exports.w=tN,t.exports.x=function(t){let i=t.split(/(,)/),e=[];for(let t=0;t<i.length;t++){let r=i[t];if(","===r&&t>0&&t+1<i.length){let o=i[t-1],a=i[t+1];tt(o,a)&&(r=o+","+a,t++,e.pop())}e.push(ti(r))}return e.join("")},t.exports.y=t$,t.exports.z=ij}]);
```

## @babel/runtime@7.5.4

Correctly tiny: the file really is only `module.exports = require("regenerator-runtime")`, which points to another package. No pseudo-bundle can give it fingerprints.

**Before minify** (81 chars):

```js
module([(function(_$__e){
module.exports = require("regenerator-runtime");


})])
```

**Minified** (69 chars, 0 fingerprints):

```js
module([function(e){module.exports=require("regenerator-runtime")}]);
```

Full files: `work-complete/results/pseudobundles-manual/<package>.raw.js` and `.min.js`. These are examples only: they are NOT added to any fingerprint index (the counts come from a throw-away dolospy index in memory).

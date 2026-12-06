// Browser port of scripts/check_punctuation.py. No network or mutation.
export function check(text, protect=[]) {
  const points=Array.from(text), offsets=[0], mask=new Uint8Array(points.length);
  for(const ch of points)offsets.push(offsets.at(-1)+ch.length);
  const index=(n)=>{let lo=0,hi=offsets.length-1;while(lo<hi){const m=(lo+hi+1)>>1;if(offsets[m]<=n)lo=m;else hi=m-1}return lo};
  for(const literal of protect){
    if(!literal||!text.includes(literal))throw Error("Protected literal is empty or not present: "+literal);
    let from=0,i;
    while((i=text.indexOf(literal,from))>=0){mask.fill(1,index(i),index(i+literal.length));from=i+1}
  }
  const visible=points.map((ch,i)=>mask[i]&&!/[\r\n]/u.test(ch)?"\0":ch).join("");
  const chars=Array.from(visible), vOffsets=[0], starts=[0], issues=[];
  for(let i=0;i<chars.length;i++){vOffsets.push(vOffsets.at(-1)+chars[i].length);if(chars[i]==="\n")starts.push(i+1)}
  const vi=(n)=>{let lo=0,hi=vOffsets.length-1;while(lo<hi){const m=(lo+hi+1)>>1;if(vOffsets[m]<=n)lo=m;else hi=m-1}return lo};
  function emit(code,i,detail){let lo=0,hi=starts.length-1;while(lo<hi){const m=(lo+hi+1)>>1;if(starts[m]<=i)lo=m;else hi=m-1}issues.push({code,line:lo+1,column:i-starts[lo]+1,detail})}
  const digits="0-9০-৯", num="["+digits+"]+(?:[,.]["+digits+"]+)*", dash=/[\u2013\u2014\u2015]/u;
  const range=new RegExp("(?<![\\p{L}\\p{N}_])"+num+"[ \\t]*[\\u2013\\u2014\\u2015][ \\t]*"+num+"(?![\\p{L}\\p{N}_])","gu");
  const ranges=new Set();
  for(const m of visible.matchAll(range)){const start=vi(m.index);Array.from(m[0]).forEach((c,i)=>{if(dash.test(c))ranges.add(start+i)})}
  chars.forEach((ch,i)=>{
    if(dash.test(ch)&&!ranges.has(i))emit("dash",i,"U+"+ch.codePointAt(0).toString(16).toUpperCase().padStart(4,"0")+" punctuation");
    else if(ch==="\u200b")emit("zero_width_space",i,"U+200B");
    else if(ch==="\ufeff")emit("bom",i,"U+FEFF");
  });
  for(const m of visible.matchAll(/[^\0\r\n]+/gu)){const normal=m[0].normalize("NFC");if(normal!==m[0]){const a=Array.from(m[0]),b=Array.from(normal);let i=a.findIndex((c,j)=>j<b.length&&c!==b[j]);emit("non_nfc",vi(m.index)+Math.max(0,i),"segment is not NFC; review canonical normalization")}}
  for(const m of visible.matchAll(/[0-9০-৯]+(?:(?:[,.​\ufeff])?[0-9০-৯]+)*/gu))if(/[0-9]/.test(m[0])&&/[০-৯]/u.test(m[0]))emit("mixed_digits",vi(m.index),"Bangla and ASCII digits in one numeric token");
  for(const m of visible.matchAll(/[ \t]+(?=[।,])/gu))emit("space_before_punctuation",vi(m.index),"space before danda or comma");
  for(const m of visible.matchAll(/ {2,}/gu)){const a=m.index,b=a+m[0].length,lineStart=visible.lastIndexOf("\n",a-1)+1;if(!visible.slice(lineStart,a).trim())continue;if(b<visible.length&&/[\r\n]/.test(visible[b])&&m[0].length===2)continue;emit("double_space",vi(a),"multiple spaces inside prose")}
  visible.split("\n").forEach((line,i)=>{if(line.trim().startsWith("|")&&line.trim().endsWith("|"))return;for(const m of line.matchAll(/[|I]/g)){const left=line.slice(0,m.index).trimEnd(),right=line.slice(m.index+1).trimStart();if(/[\u0980-\u09ff]$/u.test(left)&&(!right||/^[\u0980-\u09ff]/u.test(right)))emit("suspect_danda",starts[i]+Array.from(line.slice(0,m.index)).length,"possible ASCII substitute for danda; review, do not auto-replace")}});
  return issues.sort((a,b)=>a.line-b.line||a.column-b.column||(a.code<b.code?-1:a.code>b.code?1:0));
}

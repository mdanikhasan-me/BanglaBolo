import {check} from "../website/bangla-punctuation-checker/checker.mjs";
import {spawnSync} from "node:child_process";
import assert from "node:assert/strict";
const fixtures=[["Python-এ UIU-র দু-একবার।",[]],["কাজ–শেষ। কাজ—শেষ। কাজ―শেষ।",[]],["মা‐মেয়ে। ৫−২।",[]],["সময় ১০–১২, 2020–2022, ৩ – ৫, 2.5–3.0।",[]],["10–১২।",[]],["Café।",[]],["Café।",[]],["বাড়ি",[]],["ক​থা﻿।",[]],["ক্‍ষ ক্‌ষ।",[]],["১২3",[]],["1,২৩৪",[]],["১.5",[]],["১২​3",[]],["১২ টাকা, 50 পয়সা।",[]],["আমি যাব |",[]],["আমি যাব I",[]],["আমি যাব|সে আসবে।",[]],["I use Python.\n| নাম | মান |\n| --- | --- |\n| ক | খ |",[]],["কথা । অন্য , কথা  আছে।",[]],["    কথা।\n  আরেক কথা।",[]],["কথা।  \nআরও কথা।",[]],["“কথা—কথা  1২​” x = 1  |  2 https://example.org/a—b।",["“কথা—কথা  1২​”","x = 1  |  2","https://example.org/a—b"]],["“কথা—কথা” অন্য—কথা।",["“কথা—কথা”"]],["কথা।\nকথা—কথা।",[]],["🙂 কথা—কথা।",[]],["🙂🙂 কথা।\nকথা​।",["🙂"]],["কথা।",["absent"]],["কথা।",[""]],["কথা—কথা—কথা।",["কথা—কথা"]]];
const p=spawnSync("python3",["-c",`import json,sys,dataclasses
from scripts.check_punctuation import check
out=[]
for s, protect in json.load(sys.stdin):
    try: out.append([dataclasses.asdict(x) for x in check(s,protect)])
    except ValueError: out.append(None)
print(json.dumps(out,ensure_ascii=False))`],{input:JSON.stringify(fixtures),encoding:"utf8"});
assert.equal(p.status,0,p.stderr);
const expected=JSON.parse(p.stdout);
fixtures.forEach(([s,protect],i)=>{let got;try{got=check(s,protect)}catch{got=null}assert.deepEqual(got,expected[i],"fixture "+(i+1))});
console.log("CHECKER PARITY",fixtures.length+"/"+fixtures.length,"fixtures matched");

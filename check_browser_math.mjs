import fs from 'node:fs';import assert from 'node:assert/strict';import {evaluate} from './site/model.mjs';
const fraction=x=>{const [a,b]=x.split('/').map(Number);return a/(b??1)};
const names=['p','s','t','q','u','a','F','M','C'];
const rows=JSON.parse(fs.readFileSync('results/worlds.json'));
for(const row of rows){const v=Object.fromEntries(Object.values(row.parameters).map((x,i)=>[names[i],Number(x)]));const got=evaluate(v);for(const [policy,m] of Object.entries(row.policies))for(const [key,x] of Object.entries(m))assert.ok(Math.abs(got.policies[policy][key]-fraction(x))<1e-10,`${row.id}/${policy}/${key}`);}
assert.throws(()=>evaluate({p:2,s:1,t:1,q:1,u:0,a:1,F:1,M:1,C:0}));
console.log(`Browser mathematics matches all ${rows.length} exact rational worlds.`);

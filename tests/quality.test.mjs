import test from 'node:test';
import assert from 'node:assert/strict';
import {createQualityController,summarizeFrames} from '../skills/universal-3d-web-pro/assets/templates/shared/quality.mjs';
import {detectCapabilities} from '../skills/universal-3d-web-pro/assets/templates/shared/capabilities.mjs';
test('frame metrics filter invalid input and calculate nearest-rank p95',()=>{
 assert.deepEqual(summarizeFrames([10,20,30,0,NaN]),{count:3,meanMs:20,p95Ms:30,fps:50});
 assert.equal(summarizeFrames([0,NaN]),null);
});
test('quality drops, cooldown prevents thrash, sustained recovery increases',()=>{
 const q=createQualityController({windowSize:2,cooldownMs:100,initial:2});
 assert.equal(q.sample(30,0),null);assert.equal(q.sample(30,1).profile.name,'mobile');
 q.sample(8,10);assert.equal(q.sample(8,11),null);
 q.sample(8,50);assert.equal(q.sample(8,51),null);
 q.sample(8,110);assert.equal(q.sample(8,111).profile.name,'balanced');
});
test('quality rejects invalid bounds',()=>assert.throws(()=>createQualityController({initial:5})));
test('capability probe handles null and rejected adapters',async()=>{
 assert.deepEqual(await detectCapabilities({navigatorObject:{gpu:{requestAdapter:async()=>{throw Error('no')}}},documentObject:{createElement:()=>({getContext:()=>null})},secure:true}),{webgpu:false,webgl2:false,preferred:'html'});
 assert.equal((await detectCapabilities({navigatorObject:{gpu:{requestAdapter:async()=>({})}},secure:true})).preferred,'webgpu');
});

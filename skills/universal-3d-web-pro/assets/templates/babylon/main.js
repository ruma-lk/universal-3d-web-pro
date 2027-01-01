import {Engine} from '@babylonjs/core/Engines/engine.js';
import {Scene} from '@babylonjs/core/scene.js';
import {ArcRotateCamera} from '@babylonjs/core/Cameras/arcRotateCamera.js';
import {Vector3} from '@babylonjs/core/Maths/math.vector.js';
import {Color3,Color4} from '@babylonjs/core/Maths/math.color.js';
import {HemisphericLight} from '@babylonjs/core/Lights/hemisphericLight.js';
import {CreateTorus} from '@babylonjs/core/Meshes/Builders/torusBuilder.js';
import {StandardMaterial} from '@babylonjs/core/Materials/standardMaterial.js';
import '../shared/style.css';
const canvas=document.querySelector('#scene'),status=document.querySelector('#status');
let engine,scene,observer;
try{
  if(!Engine.isSupported())throw Error('Unsupported graphics');
  engine=new Engine(canvas,true);scene=new Scene(engine);scene.clearColor=new Color4(.15,.21,.27,1);
  new ArcRotateCamera('camera',Math.PI/2,Math.PI/3,5,Vector3.Zero(),scene);
  const light=new HemisphericLight('light',new Vector3(1,2,1),scene);light.intensity=1.5;
  const mesh=CreateTorus('object',{diameter:2,thickness:.5,tessellation:64},scene);
  const material=new StandardMaterial('material',scene);material.diffuseColor=new Color3(.24,.65,.85);mesh.material=material;
  const ctrl=new AbortController(),opts={signal:ctrl.signal};
  const render=()=>scene.render();
  document.querySelector('#left').addEventListener('click',()=>{mesh.rotation.x-=.3;render()},opts);
  document.querySelector('#right').addEventListener('click',()=>{mesh.rotation.x+=.3;render()},opts);
  observer=new ResizeObserver(()=>{engine.resize();render()});observer.observe(canvas.parentElement);
  addEventListener('pagehide',()=>{ctrl.abort();observer.disconnect();scene.dispose();engine.dispose()},{once:true});
  render();status.textContent='3D preview ready.';
}catch(e){observer?.disconnect();scene?.dispose();engine?.dispose();canvas.replaceWith(document.createTextNode('3D preview unavailable.'));status.textContent='Graphics unavailable.';console.warn(e)}

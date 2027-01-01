import * as THREE from 'three';
import {createQualityController} from '../shared/quality.mjs';
import '../shared/style.css';
const host=document.querySelector('#viewport'),status=document.querySelector('#status');
const preference=matchMedia('(prefers-reduced-motion: reduce)');
let cleanup=()=>{};
try {
  const renderer=new THREE.WebGLRenderer({antialias:true,alpha:false});
  const scene=new THREE.Scene();scene.background=new THREE.Color(0x263744);
  const camera=new THREE.PerspectiveCamera(42,1,.1,40);camera.position.set(0,1.3,5);camera.lookAt(0,0,0);
  const geometry=new THREE.TorusKnotGeometry(.85,.25,128,24);
  const material=new THREE.MeshStandardMaterial({color:0x61b6e0,metalness:.55,roughness:.26});
  const mesh=new THREE.Mesh(geometry,material);scene.add(mesh);
  scene.add(new THREE.HemisphereLight(0xddeeff,0x28313a,2));
  const key=new THREE.DirectionalLight(0xffe4be,3);key.position.set(3,4,4);scene.add(key);
  const rim=new THREE.DirectionalLight(0x72b7ff,2);rim.position.set(-3,1,-2);scene.add(rim);
  host.replaceChildren(renderer.domElement);
  const quality=createQualityController();
  let motion=!preference.matches,last=0,id=0,disposed=false;
  function resize(){if(disposed)return;renderer.setPixelRatio(Math.min(devicePixelRatio,quality.profile.dpr));renderer.setSize(host.clientWidth,host.clientHeight,false);camera.aspect=host.clientWidth/Math.max(1,host.clientHeight);camera.updateProjectionMatrix();renderer.render(scene,camera)}
  function tick(t){id=0;if(disposed||document.hidden||!motion)return;const dt=last?Math.min(t-last,100):0;last=t;if(dt&&quality.sample(dt,t))resize();mesh.rotation.y+=dt*.00045;renderer.render(scene,camera);id=requestAnimationFrame(tick)}
  function sync(){cancelAnimationFrame(id);id=0;last=0;quality.reset();if(!disposed&&motion&&!document.hidden)id=requestAnimationFrame(tick)}
  const observer=new ResizeObserver(resize);observer.observe(host);
  const controls=new AbortController(),opt={signal:controls.signal};
  document.querySelector('#left').addEventListener('click',()=>{mesh.rotation.y-=.3;resize()},opt);
  document.querySelector('#right').addEventListener('click',()=>{mesh.rotation.y+=.3;resize()},opt);
  document.querySelector('#motion').addEventListener('click',()=>{motion=!motion;sync();status.textContent=motion?'Motion on':'Motion off'},opt);
  preference.addEventListener('change',e=>{motion=!e.matches;sync()},opt);
  document.addEventListener('visibilitychange',sync,opt);
  renderer.domElement.addEventListener('webglcontextlost',e=>{e.preventDefault();cleanup();host.textContent='3D preview unavailable. Reload the page to retry.';status.textContent='Graphics context lost.'},opt);
  cleanup=()=>{if(disposed)return;disposed=true;cancelAnimationFrame(id);observer.disconnect();controls.abort();geometry.dispose();material.dispose();renderer.dispose();renderer.domElement.remove()};
  addEventListener('pagehide',cleanup,{once:true});
  resize();sync();status.textContent='3D preview ready.';
} catch(e) { cleanup();host.textContent='3D preview unavailable on this device.';status.textContent='Use the page without the preview.';console.warn(e); }

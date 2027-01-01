import React,{useEffect,useState} from 'react';
import {Canvas} from '@react-three/fiber';
class Boundary extends React.Component{
  state={failed:false};
  static getDerivedStateFromError(){return {failed:true}}
  render(){return this.state.failed?<p role="status">3D preview unavailable.</p>:this.props.children}
}
export default function App(){
  const [angle,setAngle]=useState(0),[supported,setSupported]=useState(null);
  useEffect(()=>{let canvas=document.createElement('canvas');try{let gl=canvas.getContext('webgl2');setSupported(!!gl);gl?.getExtension('WEBGL_lose_context')?.loseContext()}catch{setSupported(false)}},[]);
  return <main><h1>Interactive 3D object</h1><p>Use the rotation buttons to inspect a geometric object.</p><div id="viewport" role="img" aria-label="Metallic blue torus"><Boundary>{supported===true?<Canvas frameloop="demand" dpr={[1,1.5]} camera={{position:[0,1,5],fov:42}} fallback={<p>3D unavailable.</p>}>
    <color attach="background" args={['#263744']}/><hemisphereLight args={['#ddeeFF','#28313a',2]}/><directionalLight position={[3,4,4]} intensity={3}/><directionalLight position={[-3,1,-2]} intensity={2}/>
    <mesh rotation={[0,angle,0]}><torusKnotGeometry args={[.85,.25,128,24]}/><meshStandardMaterial color="#61b6e0" metalness={.55} roughness={.26}/></mesh>
  </Canvas>:<p role="status">{supported===null?'Loading…':'3D preview unavailable.'}</p>}</Boundary></div><button onClick={()=>setAngle(a=>a-.3)}>Rotate left</button><button onClick={()=>setAngle(a=>a+.3)}>Rotate right</button></main>
}

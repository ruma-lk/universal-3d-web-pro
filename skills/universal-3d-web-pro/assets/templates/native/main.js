import '../shared/style.css';
const host=document.querySelector('#viewport'),status=document.querySelector('#status');
let cleanup=()=>{},observer,stopped=false;
function surface(){const c=document.createElement('canvas');c.setAttribute('aria-label','Colored triangle');c.setAttribute('role','img');return c}
function resize(c){const ratio=Math.min(devicePixelRatio,1.5);c.width=Math.max(1,Math.round(host.clientWidth*ratio));c.height=Math.max(1,Math.round(host.clientHeight*ratio))}
function install(canvas,draw,dispose,label){
 if(stopped){dispose();return}
 host.replaceChildren(canvas);status.textContent=label;
 function render(){resize(canvas);draw()}
 observer=new ResizeObserver(render);observer.observe(host);
 cleanup=()=>{observer.disconnect();dispose();canvas.remove()};
 render();
}
function basicGL(){
 let canvas=surface(),gl=canvas.getContext('webgl2');if(!gl)throw Error('No WebGL2');
 const vsI=gl.VERTEX_SHADER,fsI=gl.FRAGMENT_SHADER,program=gl.createProgram();
 function compile(type,source){const shader=gl.createShader(type);gl.shaderSource(shader,source);gl.compileShader(shader);if(!gl.getShaderParameter(shader,gl.COMPILE_STATUS)){const msg=gl.getShaderInfoLog(shader);gl.deleteShader(shader);throw Error(msg)}return shader}
 let vs,fs,vao;
 try{
  vs=compile(vsI,'#version 300 es\nconst vec2 pts[3]=vec2[3](vec2(-.65,-.6),vec2(.65,-.6),vec2(0.,.65));void main(){gl_Position=vec4(pts[gl_VertexID],0.,1.);}');
  fs=compile(fsI,'#version 300 es\nprecision highp float;out vec4 col;void main(){col=vec4(.3,.7,.95,1.);}');
  gl.attachShader(program,vs);gl.attachShader(program,fs);gl.linkProgram(program);
  if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
  vao=gl.createVertexArray();
  install(canvas,()=>{gl.viewport(0,0,canvas.width,canvas.height);gl.clearColor(.15,.21,.27,1);gl.clear(gl.COLOR_BUFFER_BIT);gl.useProgram(program);gl.bindVertexArray(vao);gl.drawArrays(gl.TRIANGLES,0,3)},()=>{gl.deleteVertexArray(vao);gl.deleteProgram(program);gl.deleteShader(vs);gl.deleteShader(fs)},'WebGL2 fallback');
  canvas.addEventListener('webglcontextlost',()=>{cleanup();host.textContent='Graphics context lost.';status.textContent='Reload to retry.'},{once:true});
 }catch(e){gl.deleteVertexArray(vao);gl.deleteProgram(program);gl.deleteShader(vs);gl.deleteShader(fs);throw e}
}
async function gpu(){
 if(!isSecureContext||!navigator.gpu)throw Error('No WebGPU');
 const adapter=await navigator.gpu.requestAdapter();if(!adapter)throw Error('No adapter');
 const device=await adapter.requestDevice();
 let canvas=surface(),ctx=canvas.getContext('webgpu');
 try{
 if(!ctx)throw Error('No WebGPU canvas context');
 const format=navigator.gpu.getPreferredCanvasFormat();
 ctx.configure({device,format,alphaMode:'opaque'});
 const module=device.createShaderModule({code:`
 @vertex fn vert(@builtin(vertex_index) i:u32)->@builtin(position) vec4<f32>{
   var points=array<vec2<f32>,3>(vec2<f32>(-.65,-.6),vec2<f32>(.65,-.6),vec2<f32>(0.,.65));
   return vec4<f32>(points[i],0.,1.);
 }
 @fragment fn frag()->@location(0) vec4<f32>{return vec4<f32>(.3,.7,.95,1.);}
 `});
 const pipeline=await device.createRenderPipelineAsync({layout:'auto',vertex:{module,entryPoint:'vert'},fragment:{module,entryPoint:'frag',targets:[{format}]},primitive:{topology:'triangle-list'}});
 install(canvas,()=>{const enc=device.createCommandEncoder();const pass=enc.beginRenderPass({colorAttachments:[{view:ctx.getCurrentTexture().createView(),clearValue:{r:.15,g:.21,b:.27,a:1},loadOp:'clear',storeOp:'store'}]});pass.setPipeline(pipeline);pass.draw(3);pass.end();device.queue.submit([enc.finish()])},()=>{ctx.unconfigure();device.destroy()},'WebGPU renderer');
 device.lost.then(info=>{if(stopped||info.reason==='destroyed')return;cleanup();fallback()});
 }catch(e){ctx?.unconfigure();device.destroy();throw e}
}
function fallback(){if(stopped)return;try{basicGL()}catch(e){host.textContent='Graphics unavailable. A blue triangle on a dark background is the intended preview.';status.textContent='HTML fallback';console.warn(e)}}
addEventListener('pagehide',()=>{stopped=true;cleanup()},{once:true});
gpu().catch(fallback);

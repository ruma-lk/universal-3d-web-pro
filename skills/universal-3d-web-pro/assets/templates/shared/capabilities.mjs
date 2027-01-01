// Probe on a temporary canvas: contexts cannot be mixed on the main canvas.
export async function detectCapabilities({navigatorObject=globalThis.navigator,documentObject=globalThis.document,secure=globalThis.isSecureContext===true}={}) {
  let webgpu=false,webgl2=false;
  if(secure&&navigatorObject?.gpu) {
    try { webgpu=Boolean(await navigatorObject.gpu.requestAdapter()); } catch {}
  }
  try {
    const canvas=documentObject?.createElement('canvas');
    const gl=canvas?.getContext('webgl2');
    webgl2=Boolean(gl);
    gl?.getExtension('WEBGL_lose_context')?.loseContext();
  } catch {}
  return {webgpu,webgl2,preferred:webgpu?'webgpu':webgl2?'webgl2':'html'};
}

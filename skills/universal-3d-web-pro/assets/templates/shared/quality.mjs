// Pure quality policy. Targets are starting points, not measured device classes.
export const tiers = Object.freeze([
  {name:'fallback',dpr:1,shadowSize:0,particles:0,reflections:false},
  {name:'mobile',dpr:1,shadowSize:512,particles:250,reflections:false},
  {name:'balanced',dpr:1.5,shadowSize:1024,particles:1000,reflections:false},
  {name:'high',dpr:1.75,shadowSize:2048,particles:4000,reflections:true},
  {name:'ultra',dpr:2,shadowSize:2048,particles:10000,reflections:true}
].map(Object.freeze));
export function summarizeFrames(samples) {
  const x = samples.filter(n=>Number.isFinite(n)&&n>0).sort((a,b)=>a-b);
  if (!x.length) return null;
  const mean=x.reduce((a,b)=>a+b,0)/x.length;
  return {count:x.length,meanMs:mean,p95Ms:x[Math.ceil(x.length*.95)-1],fps:1000/mean};
}
export function createQualityController({initial=2,min=1,max=4,targetMs=1000/60,windowSize=90,cooldownMs=6000}={}) {
  if (![initial,min,max,windowSize].every(Number.isInteger)||min<0||max>=tiers.length||min>initial||initial>max||windowSize<1||!Number.isFinite(targetMs)||targetMs<=0||!Number.isFinite(cooldownMs)||cooldownMs<0) throw new RangeError('Invalid quality settings');
  let tier=initial, frames=[], changed=-Infinity, goodWindows=0;
  return {
    get profile(){return tiers[tier];},
    reset(){frames=[];goodWindows=0;},
    sample(ms,now) {
      if(!Number.isFinite(ms)||ms<=0||ms>250||!Number.isFinite(now))return null;
      frames.push(ms);
      if(frames.length<windowSize)return null;
      const metrics=summarizeFrames(frames);frames=[];
      if(metrics.p95Ms<targetMs*0.85) goodWindows++;else goodWindows=0;
      if(now-changed<cooldownMs)return null;
      let next=tier;
      if(metrics.p95Ms>targetMs*1.2)next=Math.max(min,tier-1);
      else if(goodWindows>=3)next=Math.min(max,tier+1);
      if(next===tier)return null;
      tier=next;changed=now;goodWindows=0;
      return {profile:tiers[tier],metrics};
    }
  };
}

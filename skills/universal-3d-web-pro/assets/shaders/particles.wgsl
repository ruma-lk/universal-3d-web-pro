// Experimental compute reference: host must allocate aligned storage/uniform buffers,
// set dispatch count ceil(particleCount/64), and validate the pipeline.
struct Particle { pos: vec4<f32>, vel: vec4<f32> }
struct Params { dt: f32, count: u32, gravity: f32, floorY: f32 }
@group(0) @binding(0) var<storage, read_write> particles: array<Particle>;
@group(0) @binding(1) var<uniform> params: Params;
@compute @workgroup_size(64)
fn main(@builtin(global_invocation_id) id: vec3<u32>) {
  if (id.x >= min(params.count,arrayLength(&particles))) { return; }
  let dt = clamp(params.dt,0.0,0.05);
  var p = particles[id.x];
  p.vel.y -= params.gravity * dt;
  p.pos = vec4<f32>(p.pos.xyz + p.vel.xyz * dt, p.pos.w);
  if (p.pos.y < params.floorY) {
    p.pos.y = params.floorY;
    p.vel.y = abs(p.vel.y) * 0.5;
  }
  particles[id.x] = p;
}

// Experimental utility: integrate in a vertex shader, units are scene meters.
vec3 waveOffset(vec2 p, float t, vec2 direction, float amplitude, float wavelength, float speed) {
  vec2 d = normalize(direction + vec2(0.000001));
  float k = 6.28318530718 / max(wavelength, 0.001);
  float phase = k * dot(d, p) - speed * t;
  float a = max(amplitude, 0.0);
  float steep = min(a, 0.8/k);
  return vec3(d.x*steep*cos(phase), a*sin(phase), d.y*steep*cos(phase));
}
float fresnelSchlick(float cosine, float f0) {
  return f0 + (1.0-f0)*pow(1.0-clamp(cosine,0.0,1.0),5.0);
}

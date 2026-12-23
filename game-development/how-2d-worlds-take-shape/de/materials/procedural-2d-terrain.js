/* Island lab · MIT · Stefan Neidig · 2026
 * AI-generated for personal study. Check results before relying on or citing them.
 * Pure data layer. Works as a classic browser script or a CommonJS module.
 */
const Island = (() => {
  "use strict";
  const W = 72, H = 48, START = [17, 24], END = [54, 24];
  const DIR = [[0,-1], [1,0], [0,1], [-1,0]];
  const inside = (x, y) => x >= 0 && x < W && y >= 0 && y < H;
  const grid = f => Array.from({length: H}, (_, y) =>
    Array.from({length: W}, (_, x) => f(x,y)));

  // Stateless integer mixer for visual variation, with independent channels.
  function sample(seed, x, y, channel = 0) {
    let n = seed ^ Math.imul(x, 0x9e3779b1)
      ^ Math.imul(y, 0x85ebca77) ^ Math.imul(channel, 0xc2b2ae3d);
    n = Math.imul(n ^ (n >>> 16), 0x7feb352d);
    n = Math.imul(n ^ (n >>> 15), 0x846ca68b);
    return ((n ^ (n >>> 16)) >>> 0) / 4294967296;
  }

  const fade = t => t * t * (3 - 2 * t);
  const mix = (a, b, t) => a + (b - a) * t;
  function noise(seed, x, y, size, channel) {
    const u = x / size, v = y / size;
    const i = Math.floor(u), j = Math.floor(v);
    const tx = fade(u - i), ty = fade(v - j);
    const at = (a,b) => sample(seed, a, b, channel);
    const top = mix(at(i,j), at(i+1,j), tx);
    const bottom = mix(at(i,j+1), at(i+1,j+1), tx);
    return mix(top, bottom, ty);
  }

  function field(seed, x, y, size, count, base = 1) {
    let sum = 0, weight = 1, total = 0;
    for (let k = 0; k < count; k++) {
      sum += weight * noise(seed,x,y,size,base+k);
      total += weight;
      weight *= 0.5;
      size *= 0.5;
    }
    return sum / total;
  }

  function height(seed, x, y, size = 16, count = 4) {
    const dx = (2*x + 1 - W) / W;
    const dy = (2*y + 1 - H) / H;
    const f = field(seed,x,y,size,count);
    return 0.61 + 0.62*(f - 0.5) - 0.32*(dx*dx + dy*dy);
  }

  function flood(open, starts) {
    const dist = grid(() => -1), parent = grid(() => null);
    const queue = [];
    function add(x,y,d,from) {
      if (!inside(x,y) || !open[y][x] || dist[y][x] !== -1) return;
      dist[y][x] = d;
      parent[y][x] = from;
      queue.push([x,y]);
    }
    for (const [x,y] of starts) add(x,y,0,null);
    for (let head = 0; head < queue.length; head++) {
      const [x,y] = queue[head];
      for (const [dx,dy] of DIR) {
        add(x+dx,y+dy,dist[y][x]+1,queue[head]);
      }
    }
    return {dist, parent, count: queue.length};
  }

  function route(open, start = START, end = END) {
    const {dist,parent,count} = flood(open,[start]);
    const [x,y] = end, steps = dist[y][x];
    const path = [];
    if (steps >= 0) {
      for (let p = end; p; p = parent[p[1]][p[0]]) path.push(p);
      path.reverse();
    }
    return {path,steps,dist,count};
  }

  // Terrain IDs: 0 ocean, 1 lake, 2 beach, 3 meadow, 4 woodland, 5 rock.
  function build(seed, sea = 0.5, size = 16, count = 4) {
    const z = grid((x,y) => height(seed,x,y,size,count));
    const wet = grid((x,y) => field(seed,x,y,12,3,11));
    const rim = (x,y) => x === 0 || y === 0 || x === W-1 || y === H-1;
    const water = grid((x,y) => rim(x,y) || z[y][x] < sea);
    const ocean = flood(water,[[0,0]]).dist;
    const coast = grid((x,y) => DIR.some(([a,b]) =>
      inside(x+a,y+b) && ocean[y+b][x+a] >= 0));
    const terrain = grid((x,y) => {
      if (water[y][x]) return ocean[y][x] >= 0 ? 0 : 1;
      if (z[y][x] >= 0.72) return 5;
      if (coast[y][x]) return 2;
      return wet[y][x] >= 0.55 ? 4 : 3;
    });
    const open = grid((x,y) => terrain[y][x] >= 2 && terrain[y][x] <= 4);
    const mask = grid((x,y) => DIR.reduce((bits,[a,b],k) =>
      inside(x+a,y+b) && water[y+b][x+a] ? bits | (1 << k) : bits, 0));
    const tiles = grid((x,y) => terrain[y][x]*16 + (water[y][x] ? 0 : mask[y][x]));
    const stats = Array(6).fill(0);
    for (const row of terrain) for (const t of row) stats[t]++;
    return {seed,sea,size,count,z,wet,water,terrain,open,mask,tiles,stats,
      route:route(open)};
  }
  return {W,H,START,END,DIR,grid,sample,fade,mix,noise,field,height,flood,route,build};
})();
if (typeof module !== "undefined") module.exports = Island;

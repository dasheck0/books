// Run with Node.js. The deterministic batch is the one reported in chapter 8.
const assert = require("node:assert/strict");
const I = require("./procedural-2d-terrain.js");
const low = I.build(526, 0.46);
const high = I.build(526, 0.47);
assert.equal(low.route.steps, 39);
assert.equal(high.route.steps, -1);
assert.deepEqual(low.stats, [2312,10,183,507,419,25]);
assert.deepEqual(high.stats, [2408,0,198,468,357,25]);
assert.equal(low.route.count,1090);
assert.equal(high.route.count,423);
assert.equal(high.tiles[25][32],41);
assert.equal(low.tiles[25][32],33);
assert.equal(I.build(526, 0.4698).route.steps,39);
assert.equal(I.build(526, 0.46981).route.steps,-1);
const patch = high.open.map(row => row.slice());
patch[25][31] = true;
assert.equal(I.route(patch).steps,39);
assert.equal(I.route(patch).count,1009);
const summary = [];
for (const sea of [0.46, 0.47]) {
  const row = {sea, blocked:0, separated:0, connected:0, long:0};
  for (let seed=1;seed<=200;seed++) {
    const a=I.build(seed,sea);
    assert.equal(a.stats.reduce((x,y)=>x+y),I.W*I.H);
    for(let y=0;y<I.H;y++) for(let x=0;x<I.W;x++) {
      if(!x || !y || x===I.W-1 || y===I.H-1) assert.equal(a.terrain[y][x],0);
      assert.equal(a.z[y][x],I.height(seed,x,y));
      assert.equal(Math.floor(a.tiles[y][x]/16),a.terrain[y][x]);
      assert(a.tiles[y][x]>=0 && a.tiles[y][x]<96);
    }
    const {steps,path}=a.route;
    if(!a.open[24][17] || !a.open[24][54]) {row.blocked++;assert.equal(steps,-1);}
    else if(steps<0) row.separated++;
    else {
      row.connected++;
      if(steps>=45) row.long++;
      assert.deepEqual(path[0],I.START);
      assert.deepEqual(path.at(-1),I.END);
      assert.equal(steps,path.length-1);
      path.forEach(([x,y],i)=>{
        assert(a.open[y][x]);
        if(i)assert.equal(Math.abs(x-path[i-1][0])+Math.abs(y-path[i-1][1]),1);
      });
    }
  }
  summary.push(row);
}
console.table(summary);


assert.deepEqual(summary, [
  {sea:0.46,blocked:85,separated:4,connected:111,long:5},
  {sea:0.47,blocked:98,separated:4,connected:98,long:6}
]);
assert.deepEqual([1,2,3,4].map(n=>I.build(526,0.46,16,n).route.steps),[-1,47,37,39]);
assert.deepEqual([0.46,0.47].map(s=>I.build(111,s).route.steps),[39,47]);
assert.equal(I.route(high.open,I.END,I.START).count,585);
const fallenTree = low.open.map(row=>row.slice());
fallenTree[25][31] = false;
assert.equal(I.route(fallenTree).steps,41);
assert.deepEqual([0.4698,0.46981].map(s=>I.build(526,s).route.count),[1010,424]);

// Relocate each endpoint independently within a diamond of radius three.
// Break ties by row, then column. No search for connected pairs.
function nearby(open, [x, y]) {
  for (let r = 0; r <= 3; r++) {
    for (let j = y - r; j <= y + r; j++) {
      for (let i = x - r; i <= x + r; i++) {
        if (Math.abs(i-x)+Math.abs(j-y) === r && open[j]?.[i]) return [i,j];
      }
    }
  }
  return null;
}
function classify(a, start, end) {
  if (!start || !end || !a.open[start[1]][start[0]] || !a.open[end[1]][end[0]]) return "B";
  return I.route(a.open,start,end).steps < 0 ? "S" : "C";
}
const moves = {}, tides = {};
for(let seed=1;seed<=200;seed++) {
  const a=I.build(seed,0.46), b=I.build(seed,0.47);
  const c=classify(a,I.START,I.END), d=classify(b,I.START,I.END);
  const start=nearby(a.open,I.START), end=nearby(a.open,I.END);
  const e=classify(a,start,end);
  moves[c+e]=(moves[c+e]||0)+1;
  tides[c+d]=(tides[c+d]||0)+1;
}
console.log({moves,tides});
assert.deepEqual(moves,{CC:111,BB:27,BC:54,BS:4,SS:4});
assert.deepEqual(tides,{CC:98,CB:10,BB:85,CS:3,SB:3,SS:1});

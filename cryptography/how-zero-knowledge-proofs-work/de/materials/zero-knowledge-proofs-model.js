// MIT License, Stefan Neidig 2026. A teaching model only. No cryptography.
const model = (() => {
  const edges = ['AB','BC','CD','AD','AC','BD'];
  const vertices = 'ABCD';
  const pick = array => array[Math.floor(Math.random() * array.length)];
  const palettes = ['012','021','102','120','201','210'];
  function prepare(all, repeated = pick(edges), palette = pick(palettes)) {
    const plan = {};
    let other = 1;
    for (const letter of vertices) {
      const index = all ? (repeated.includes(letter) ? 0 : other++) : '0121'[vertices.indexOf(letter)];
      plan[letter] = Number(palette[index]);
    }
    const allowed = edges.slice(0, all ? 6 : 4);
    let sealed = true;
    return edge => {
      if (!sealed || !allowed.includes(edge)) return null;
      sealed = false;
      const colors = [...edge].map(letter => plan[letter]);
      return {edge, colors, match: colors[0] === colors[1]};
    };
  }
  const unseen = count => (5/6) ** count;
  function simulate(count, trials) {
    let unnoticed = 0;
    for (let i=0; i<trials; i++) {
      let passed = true;
      for (let j=0; j<count; j++) {
        if (prepare(true)(pick(edges)).match) { passed = false; break; }
      }
      if (passed) unnoticed++;
    }
    return unnoticed;
  }
  // Fictional proof data. Both lists have entries for both participants.
  const labels = {Ada: {Winter:'K4F', Sommer:'R8T'}, Ben: {Winter:'Q2M', Sommer:'V7D'}};
  function issue(person, scope, choice, list, index) {
    const proof = 'P-' + ([73,91][index] ?? 100 + index);
    return {proof, mark:labels[person][scope], scope, choice, list, valid:true};
  }
  function decide(rows, message) {
    const duplicate = rows.some(row => row.counted &&
      row.scope === message.scope && row.mark === message.mark);
    const reason = !message.valid ? 'invalid' : message.list !== 'W7' ? 'old' :
      duplicate ? 'used' : 'first';
    return {...message, reason, counted:reason === 'first'};
  }
  return {edges, pick, palettes, prepare, unseen, simulate, issue, decide};
})();

const fs = require('fs');
const f = 'frontend_100.json';
let data = JSON.parse(fs.readFileSync(f, 'utf8'));
let q = data.find(q => q.question.includes('Preloading'));
q.answer = q.answer.replace('C1[Low Priority (Idle Time)]', 'C1["Low Priority (Idle Time)"]');
fs.writeFileSync(f, JSON.stringify(data, null, 2));
console.log('Fixed Mermaid syntax in frontend_100.json');

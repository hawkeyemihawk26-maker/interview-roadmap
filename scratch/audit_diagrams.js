const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'src', 'data', 'roadmap-data.json'), 'utf8'));
const aiml = data.find(d => d.slug === 'dsa');

console.log('=== FULL AI/ML DIAGRAM AUDIT ===');
console.log('Total questions:', aiml.interviewVault.length);
console.log('');

const missing = [];
const present = [];

aiml.interviewVault.forEach((q, i) => {
  const hasMermaid = q.answer && q.answer.includes('```mermaid');
  if (hasMermaid) {
    present.push({ index: i, id: q.id, question: q.question });
  } else {
    missing.push({ index: i, id: q.id, question: q.question, answerLen: q.answer ? q.answer.length : 0 });
  }
});

console.log('--- QUESTIONS WITH DIAGRAMS (' + present.length + ') ---');
present.forEach(q => {
  console.log('  [OK] ' + q.index + ' | ' + q.id + ' | ' + q.question.substring(0, 80));
});

console.log('');
console.log('--- QUESTIONS MISSING DIAGRAMS (' + missing.length + ') ---');
missing.forEach(q => {
  console.log('  [MISSING] ' + q.index + ' | ' + q.id + ' | ' + q.question.substring(0, 80) + ' (answer: ' + q.answerLen + ' chars)');
});

console.log('');
console.log('SUMMARY: ' + present.length + ' have diagrams, ' + missing.length + ' missing');

// Write missing list to a file for reference
fs.writeFileSync(path.join(__dirname, 'missing_diagrams_list.json'), JSON.stringify(missing, null, 2));
console.log('Missing list saved to scratch/missing_diagrams_list.json');

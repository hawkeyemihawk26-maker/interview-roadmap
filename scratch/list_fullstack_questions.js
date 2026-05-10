const fs = require('fs');
const path = require('path');

const dataFile = path.join(__dirname, '..', 'src', 'data', 'roadmap-data.json');
const data = JSON.parse(fs.readFileSync(dataFile, 'utf8'));
const fullStack = data.find(d => d.slug === 'full-stack-foundations');

if (fullStack) {
  const questions = fullStack.interviewVault.map(q => ({ id: q.id, question: q.question }));
  fs.writeFileSync(
    path.join(__dirname, 'current_fullstack_questions.json'),
    JSON.stringify(questions, null, 2)
  );
  console.log('Saved current fullstack questions to scratch/current_fullstack_questions.json');
} else {
  console.error('Full Stack Foundations domain not found.');
}

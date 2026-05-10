import fs from 'fs';
import path from 'path';

const scratchDir = 'C:\\Users\\Sanjay\\.gemini\\antigravity\\brain\\a3a29366-bda0-4d6d-be6b-189c5d532b61\\scratch';
const files = fs.readdirSync(scratchDir).filter(f => f.endsWith('.json'));

let allQuestions = [];

files.forEach(file => {
  const filePath = path.join(scratchDir, file);
  const data = JSON.parse(fs.readFileSync(filePath, 'utf8'));
  allQuestions = allQuestions.concat(data);
});

fs.writeFileSync('questions.json', JSON.stringify(allQuestions, null, 2));
console.log(`Merged ${allQuestions.length} questions into questions.json`);

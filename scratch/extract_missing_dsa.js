const fs = require('fs');
const path = require('path');

const dataFile = path.join(__dirname, '..', 'src', 'data', 'roadmap-data.json');
const data = JSON.parse(fs.readFileSync(dataFile, 'utf8'));
const dsa = data.find(d => d.slug === 'dsa');

const missingIds = [
  'dsa-39', 'dsa-58', 'dsa-60', 'dsa-63', 'dsa-65', 'dsa-67', 'dsa-70',
  'dsa-77', 'dsa-79', 'dsa-80', 'dsa-84', 'dsa-85', 'dsa-86', 'dsa-88',
  'dsa-90', 'dsa-93', 'dsa-95', 'dsa-96', 'dsa-97', 'dsa-98', 'dsa-100'
];

const missingQuestions = dsa.interviewVault.filter(q => missingIds.includes(q.id));

fs.writeFileSync(
  path.join(__dirname, 'missing_dsa_details.json'),
  JSON.stringify(missingQuestions, null, 2)
);

console.log('Saved details to scratch/missing_dsa_details.json');
console.log('Total extracted:', missingQuestions.length);

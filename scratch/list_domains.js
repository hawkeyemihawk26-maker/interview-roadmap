const fs = require('fs');
const path = require('path');

const dataFile = path.join(__dirname, '..', 'src', 'data', 'roadmap-data.json');
const data = JSON.parse(fs.readFileSync(dataFile, 'utf8'));

console.log('=== DOMAINS IN ROADMAP ===');
data.forEach(domain => {
  const missing = [];
  const present = [];
  
  domain.interviewVault.forEach((q, i) => {
    const hasMermaid = q.answer && q.answer.includes('```mermaid');
    if (hasMermaid) {
      present.push(q.id);
    } else {
      missing.push(q.id);
    }
  });
  
  console.log(`Domain: ${domain.slug} (${domain.name})`);
  console.log(`  Total Questions: ${domain.interviewVault.length}`);
  console.log(`  With Diagrams: ${present.length}`);
  console.log(`  Missing Diagrams: ${missing.length}`);
  console.log('');
});

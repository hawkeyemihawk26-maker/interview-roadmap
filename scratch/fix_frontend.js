const fs = require('fs');
const path = require('path');

const f = path.join(__dirname, 'frontend_100.json');
let data = JSON.parse(fs.readFileSync(f, 'utf8'));
data.forEach(q => {
  if (q.answer) {
    // Replace literal '\n' characters with actual newlines
    q.answer = q.answer.replace(/\\n/g, '\n');
    // Replace literal '\"' characters with actual double quotes
    q.answer = q.answer.replace(/\\"/g, '"');
  }
});

fs.writeFileSync(f, JSON.stringify(data, null, 2));
console.log('Fixed frontend_100.json');

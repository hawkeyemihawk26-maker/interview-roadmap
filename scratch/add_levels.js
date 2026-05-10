const fs = require('fs');
const path = require('path');
const dataFile = path.join(__dirname, '../src/data/roadmap-data.json');
let data = JSON.parse(fs.readFileSync(dataFile, 'utf8'));

let updatedCount = 0;

data.forEach(domain => {
    domain.interviewVault.forEach(q => {
        if (!q.level) {
            if (q.difficulty === 'Hard') {
                q.level = 'advanced';
            } else {
                q.level = 'basic'; // Default for Easy and Medium
            }
            updatedCount++;
        }
    });
});

fs.writeFileSync(dataFile, JSON.stringify(data, null, 2));
console.log('Successfully added levels! Updated ' + updatedCount + ' questions.');

const fs = require('fs');
const path = require('path');

const roadmapPath = path.join(__dirname, '..', 'src', 'data', 'roadmap-data.json');
const scratchDir = __dirname;

const roadmap = JSON.parse(fs.readFileSync(roadmapPath, 'utf8'));

let updated = false;
for (const domain of roadmap) {
  if (domain.slug === 'system-design') {
    const filePath = path.join(scratchDir, 'system_design_100.json');
    if (!fs.existsSync(filePath)) {
      console.log(`⚠ File not found: ${filePath}`);
      process.exit(1);
    }
    const questions = JSON.parse(fs.readFileSync(filePath, 'utf8'));
    const oldCount = domain.interviewVault.length;
    domain.interviewVault = questions;
    console.log(`✅ ${domain.name} (${domain.slug}): ${oldCount} → ${questions.length} questions`);
    updated = true;
    break;
  }
}

if (updated) {
  fs.writeFileSync(roadmapPath, JSON.stringify(roadmap, null, 2));
  console.log('\n✅ roadmap-data.json updated successfully for System Design!');
} else {
  console.log('⚠ System Design domain not found in roadmap-data.json');
}

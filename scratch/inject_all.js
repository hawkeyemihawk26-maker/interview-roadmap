const fs = require('fs');
const path = require('path');

const roadmapPath = path.join(__dirname, '..', 'src', 'data', 'roadmap-data.json');
const scratchDir = __dirname;

// Mapping: slug -> generated file
const mapping = {
  'ai-ml': 'ai_ml_100.json',
  'frontend': 'frontend_100.json',
  'backend': 'backend_100.json',
  'aws-cloud': 'aws-cloud_100.json',
  'maang': 'maang_100.json',
  'system-design': 'system_design_100.json',
  'data-engineering': 'data_engineering_100.json',
  'devops': 'devops_100.json'
};

// Read current roadmap data
const roadmap = JSON.parse(fs.readFileSync(roadmapPath, 'utf8'));

for (const domain of roadmap) {
  const file = mapping[domain.slug];
  if (!file) {
    console.log(`⚠ No generated file for slug: ${domain.slug}`);
    continue;
  }

  const filePath = path.join(scratchDir, file);
  if (!fs.existsSync(filePath)) {
    console.log(`⚠ File not found: ${filePath}`);
    continue;
  }

  const questions = JSON.parse(fs.readFileSync(filePath, 'utf8'));
  const oldCount = domain.interviewVault.length;
  domain.interviewVault = questions;
  console.log(`✅ ${domain.name} (${domain.slug}): ${oldCount} → ${questions.length} questions`);
}

// Write back
fs.writeFileSync(roadmapPath, JSON.stringify(roadmap, null, 2));
console.log('\n✅ roadmap-data.json updated successfully!');

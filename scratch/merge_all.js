const path = require('path');
const fs = require('fs');

const roadmapPath = path.join(__dirname, '../src/data/roadmap-data.json');
const data = require(roadmapPath);

const files = {
    'ai-ml': 'ai_ml_100.json',
    'frontend': 'frontend_100.json',
    'backend': 'backend_100.json',
    'aws-cloud': 'aws-cloud_100.json',
    'maang': 'maang_100.json'
};

data.forEach(topic => {
    if (files[topic.slug]) {
        const filePath = path.join(__dirname, files[topic.slug]);
        if (fs.existsSync(filePath)) {
            const newQuestions = require(filePath);
            topic.interviewVault = newQuestions;
            console.log(`Updated ${topic.slug} with ${newQuestions.length} questions`);
        } else {
            console.log(`File not found for ${topic.slug}`);
        }
    }
});

fs.writeFileSync(roadmapPath, JSON.stringify(data, null, 2));
console.log('Successfully written to roadmap-data.json');

const fs = require('fs');
const path = require('path');

const dir = 'C:/Users/LENOVO/.gemini/antigravity/scratch/ramo-quiz';

const html = fs.readFileSync(path.join(dir, 'index.html'), 'utf-8');
const css = fs.readFileSync(path.join(dir, 'style.css'), 'utf-8');
const imagesData = fs.readFileSync(path.join(dir, 'images-data.js'), 'utf-8');
const js = fs.readFileSync(path.join(dir, 'script.js'), 'utf-8');

let standalone = html;
standalone = standalone.replace('<link rel="stylesheet" href="style.css">', `<style>\n${css}\n</style>`);
standalone = standalone.replace('<script src="images-data.js"></script>', `<script>\n${imagesData}\n</script>`);
standalone = standalone.replace('<script src="script.js"></script>', `<script>\n${js}\n</script>`);

fs.writeFileSync(path.join(dir, 'standalone.html'), standalone, 'utf-8');
console.log('Generated standalone.html successfully, size:', (fs.statSync(path.join(dir, 'standalone.html')).size / (1024 * 1024)).toFixed(2), 'MB');

// Check that the website's JSX compiles with Babel 7, the same compiler the page loads from the CDN.
// Usage: npm install --no-save @babel/standalone@7 && node scripts/check_jsx.js index.html
const fs = require("fs");
const Babel = require("@babel/standalone");

const file = process.argv[2] || "index.html";
const html = fs.readFileSync(file, "utf8");
const scripts = [...html.matchAll(/<script type="text\/babel"[^>]*>([\s\S]*?)<\/script>/g)];
if (scripts.length === 0) {
  console.error(`${file}: no <script type="text/babel"> found`);
  process.exit(1);
}
let failed = false;
scripts.forEach((match, i) => {
  try {
    Babel.transform(match[1], { presets: ["react"] });
    console.log(`${file}: babel script ${i + 1} compiles`);
  } catch (err) {
    failed = true;
    console.error(`${file}: babel script ${i + 1} failed: ${err.message.split("\n")[0]}`);
  }
});
process.exit(failed ? 1 : 0);

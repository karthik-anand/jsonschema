const Ajv = require("ajv");
const fs = require("fs");
const path = require("path");

function loadJson(filename) {
  const fullPath = path.join(__dirname, filename);
  const raw = fs.readFileSync(fullPath, "utf8");
  return JSON.parse(raw);
}

function main() {
  const schema = loadJson("visualization.schema.json");

  const ajv = new Ajv({ allErrors: true });
  const validate = ajv.compile(schema);

  const examples = [
    { name: "example1.json", data: loadJson("example1.json") },
    { name: "example2.json", data: loadJson("example2.json") }
  ];

  let allOk = true;

  for (const { name, data } of examples) {
    const ok = validate(data);
    if (!ok) {
      allOk = false;
      console.error(`Schema validation failed for ${name}`);
      console.error(validate.errors);
    } else {
      console.log(`${name} is valid.`);
    }
  }

  if (!allOk) {
    process.exitCode = 1;
  }
}

main();
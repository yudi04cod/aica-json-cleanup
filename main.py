"""Write the Node.js JSON cleanup program to /output/entry.txt.

The judged artifact is the Node source itself, so it is kept clean and
readable: one Map pass keeps the first record per id, then a numeric
sort orders the survivors. The comparison avoids subtraction so large
safe-integer ids order exactly.
"""

import os

NODE_PROGRAM = """\
const fs = require("fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// Keep the first record seen for each id; later duplicates are dropped.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort by ascending numeric id (negatives included, compared exactly).
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(cleaned));
"""


def main():
    assert len(NODE_PROGRAM) <= 1000, "program must fit the 1000-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NODE_PROGRAM)


if __name__ == "__main__":
    main()

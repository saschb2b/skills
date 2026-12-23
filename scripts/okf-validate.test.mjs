import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import test from "node:test";
import { parse } from "yaml";

const validator = fileURLToPath(new URL("../skills/engineering/okf/okf-validate.mjs", import.meta.url));

const isValidYaml = (text) => {
  try {
    parse(text);
    return true;
  } catch {
    return false;
  }
};

/** The findings for a bundle with these files, without the summary line. */
function check(files, ...options) {
  const root = mkdtempSync(join(tmpdir(), "okf-validate-"));
  try {
    for (const [path, text] of Object.entries(files)) {
      mkdirSync(dirname(join(root, path)), { recursive: true });
      writeFileSync(join(root, path), text);
    }
    const run = spawnSync(process.execPath, [validator, root, ...options], { encoding: "utf8" });
    assert.equal(run.stderr, "");
    const findings = run.stdout.split("\n").filter((line) => /^(?:info|warn|gate|error) /.test(line));
    return { findings, status: run.status };
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
}

const index = (version = "0.3") => `---\nokf_version: "${version}"\n---\n\n# Notes\n`;
const note = (fields = "", body = "") => `---\ntype: Note\n${fields}${fields && "\n"}---\n\n${body}\n`;

/** The findings for one concept, which a second one links to. */
function checkNote(fields, body, { version, files, options = ["--strict"] } = {}) {
  const page = note(fields, body);
  return check({ "index.md": index(version), "note.md": page, "other.md": note("", "[note](note.md)"), ...files }, ...options);
}

test("accepts every field in the form that the format gives", () => {
  const fields = `type: Attested Computation
title: Revenue
description: Recognized revenue for a fiscal year.
resource: https://example.com/revenue
tags: [finance, revenue]
sources:
  - id: policy
    resource: https://example.com/policy
    author: "team:finance"
    usage_count: 5000
    last_modified: "2026-04-02"
  - { resource: all queries in project X }
usage_window: { from: "2026-06-01T00:00:00Z", to: "2026-06-30T00:00:00Z" }
generated: { by: reference_agent/gemini-2.5-pro, at: "2026-06-20T14:00:00Z" }
verified: { by: "human:ahormati", at: "2026-06-25T09:00:00+02:00" }
status: deprecated
superseded_by: ../other.md
stale_after: "2126-12-31T00:00:00Z"
runtime: bigquery
parameters:
  - { name: year, type: integer, required: true }
executor: { resource: /run/bigquery.md, receipt: [job_id] }
attester: { resource: /run/equal.py }
x-acme-owner: finance`;
  const body = "# Notes\n\n## Computation\n\n```sql\nSELECT 1\n```\n\nPer the policy.[^policy]\n\n[^policy]: Policy";
  const files = {
    "index.md": `${index()}* [Revenue](finance/revenue.md) - Recognized revenue.\n* [How to run](run/)\n`,
    "finance/revenue.md": `---\n${fields}\n---\n\n${body}\n`,
    "other.md": note("", "See [how it runs](run/bigquery.md#steps)."),
    "run/bigquery.md": note("title: Run a query on BigQuery"),
    "run/equal.py": "",
    "log.md": "# Log\n\n## 2026-06-25\n\n* **Review**: Checked it.\n\n## 2026-06-20\n\n* **Creation**: Wrote it.\n",
  };
  assert.deepEqual(check(files, "--strict"), { findings: [], status: 0 });
});

test("fails on what breaks conformance", () => {
  const broken = [
    [{ "note.md": "---\ntype: Note\n\n# No end\n" }, "error note.md:1: the --- line that ends the frontmatter is missing"],
    [{ "note.md": note("title: Orders: raw") }, "error note.md:3: the frontmatter is not valid YAML"],
    [{ "note.md": note("title: One\ntitle: Two") }, 'error note.md:4: the key "title" occurs twice'],
    [{ "note.md": "---\n- type\n---\n" }, "error note.md:2: the frontmatter is not a mapping"],
    [{ "a/index.md": index() }, "error a/index.md:1: only the index.md of the bundle root has frontmatter"],
    [{ "log.md": note() }, "error log.md:1: a log.md has no frontmatter"],
    [{ "log.md": "## Last week\n" }, 'error log.md:1: the heading "Last week" is not a YYYY-MM-DD date'],
    [{ "log.md": "## 2026-02-30\n" }, 'error log.md:1: the heading "2026-02-30" is not a YYYY-MM-DD date'],
  ];
  for (const [files, expected] of broken) {
    const { findings, status } = check({ "index.md": index(), ...files });
    assert.equal(status, 1, expected);
    assert.ok(findings.some((finding) => finding.startsWith(expected)), `${expected}\n${findings.join("\n")}`);
  }
});

test("reads and rejects the same YAML as the yaml package", () => {
  const blocks = [
    "a: [x, 'y', \"z\"]\nb: { c: d, e: [f] }", "a:\n- b: 1\n  c: 2\n-\n  d: 3\n- - e", "a: [\n  b, # c\n  d\n]", "a: >-\n  b\n\n  c: d\ne: |\n    f\n    g",
    "a: b\n  c\n\n  d", "a: 'it''s'\nb: \"\\u00e9 \\\"q\\\" \\\n  r\"", "a: &x 1\nb: *x", "a: !!str 1", "a: https://b.c/d#e", '"a b": c\n\'d\' : e', "# only a comment", "a:\n  # b\n  c: d",
    "a: b: c", "a: b:", "a: [b", "a: {b: c", "a: 'b", 'a: "C:\\path"', "a: 'b' c", "a: @b", "a: - b", "a: *b", "a:\n\tb: c", "a: 1\n b: 2", "a:\n  b: 1\n c: 2", "a\nb: c", "a: [b,\nc]", "a: |\n    b\n  c", "a: 1\na: 2", "a: {b: 1, b: 2}", "a: [b,, c]",
  ];
  for (const block of blocks) {
    const { findings } = check({ "index.md": index(), "note.md": `---\n${block}\n---\n` });
    const isRejected = findings.some((finding) => finding.startsWith("error"));
    assert.equal(isRejected, !isValidYaml(block), `${block}\n${findings.join("\n")}`);
  }
});

test("gates what a producer has to act on, and warns about it without --strict", () => {
  const gated = [
    ["", "[gone](gone.md)", "note.md:5: broken link: gone.md is not in the bundle"],
    ["", "![chart](img/chart.png)", "note.md:5: broken link: img/chart.png is not in the bundle"],
    ["sources: [{ title: Policy }]", "", 'note.md: sources[0] has no "resource"'],
    ["generated: { at: 2026-06-20T14:00:00Z }", "", 'note.md: generated has no "by"'],
    ["verified: [{ by: human:a }]", "", 'note.md: verified[0] needs "by" and "at"'],
    ["status: current", "", 'note.md: status "current" is not draft, stable, or deprecated'],
    ["superseded_by: other.md", "", "note.md: superseded_by means nothing without status: deprecated"],
    ["stale_after: next year", "", 'note.md: stale_after "next year" is not a timestamp'],
    ["stale_after: 2026-06-30T14:00:00", "", 'note.md: stale_after "2026-06-30T14:00:00" is not a timestamp'],
    ["resource: gone.md", "", 'note.md: resource "gone.md" is not in the bundle'],
    ["timestamp: 2026-06-30", "", "note.md: timestamp is a key of version 0.1"],
  ];
  for (const [fields, body, message] of gated) {
    for (const [options, level, expected] of [[["--strict"], "gate ", 1], [[], "warn ", 0]]) {
      const { findings, status } = checkNote(fields, body, { options });
      assert.ok(findings.some((finding) => finding.startsWith(`${level} ${message}`)), `${level} ${message}\n${findings.join("\n")}`);
      assert.equal(status, expected, message);
    }
  }
});

test("gates a dead entry in an index, an orphan, and a page that lost its type", () => {
  const files = { "index.md": `${index()}\n* [Gone](gone.md) - Not here.\n`, "a.md": note(), "b.md": note(), "c.md": "# No type\n", "README.md": "# About\n" };
  assert.deepEqual(check(files, "--strict"), {
    findings: [
      "warn  README.md: not a concept, so readers skip it: it has no frontmatter",
      "gate  c.md: not a concept, so readers skip it: it has no frontmatter",
      "gate  index.md:7: broken entry: gone.md is not in the bundle",
      "gate  a.md: orphan: no link connects it to another concept",
      "gate  b.md: orphan: no link connects it to another concept",
    ],
    status: 1,
  });
});

test("holds a bundle to the version that it declares", () => {
  const fields = "verified: [{ by: human:a }]\nresource: lib/orders.sql";
  const files = { "a/note.md": note(fields, "[other](../other.md)"), "lib/orders.sql": "", "note.md": note("timestamp: 2026-06-30") };
  assert.equal(checkNote("", "", { files, version: "0.1" }).status, 0);
  const older = checkNote("", "", { files, version: "0.2" });
  assert.deepEqual(older.findings.filter((finding) => finding.startsWith("gate")), [
    "gate  note.md: timestamp is a key of version 0.1. Write generated: { by, at }",
  ]);
  const current = checkNote("", "", { files, version: "0.3" });
  assert.ok(current.findings.includes('gate  a/note.md: resource "lib/orders.sql" resolves only from the bundle root. Write "/lib/orders.sql"'));
});

test("finds the links that Markdown has, and no others", () => {
  const files = { "my note (1).md": note("", "[note](note.md)"), "sub/index.md": "# Sub\n", "data.csv": "" };
  const intact = [
    "[a](<my note (1).md>) [b](my%20note%20(1).md \"Title\") [c][d]\n\n[d]: ./other.md#part",
    "[a](/other.md) [b](sub/) [c](sub/index.md) [d](data.csv) [e](#here) [f](https://example.com/x.md) [g](../outside.md)",
    "`[a](gone.md)` ``[b](`gone.md)`` <!-- [c](gone.md) --> \\[d\\](gone.md)",
    "```md\n[a](gone.md)\n```\n\n~~~~\n~~~\n[b](gone.md)\n~~~~\n\n    [c](gone.md)",
  ];
  for (const body of intact) assert.deepEqual(checkNote("", body, { files: { ...files, "other.md": note("", "[a](note.md) [b](my%20note%20\\(1\\).md)") } }).findings.filter((finding) => finding.includes("note.md:")), [], body);
  const broken = ["[a](Other.md)", "[a][b]\n\n[b]: gone.md", "- One\n\n    [a](gone.md)", "| a |\n| --- |\n| [a](gone.md) |", "[![a](gone.png)](other.md)"];
  for (const body of broken) assert.match(checkNote("", body).findings.join("\n"), /broken link/, body);
});

test("reports a past review date and an outdated confirmation without a gate", () => {
  const { findings, status } = checkNote(
    'generated: { by: a/1, at: "2026-06-20T14:00:00Z" }\nverified: { by: "human:a", at: "2026-06-19T14:00:00Z" }\nstale_after: "2026-06-30"',
    "",
  );
  assert.deepEqual(findings, [
    "info  note.md: unverified: every confirmation is older than the last change",
    "info  note.md: stale: check it again. stale_after was 2026-06-30",
  ]);
  assert.equal(status, 0);
});

test("warns about a value that YAML does not read as written", () => {
  const { findings } = checkNote("title: 2026\ndescription: Fix for issue #42\ntags: a, b", "");
  assert.deepEqual(findings, [
    'warn  note.md:4: YAML drops the text from " #" on. Quote the value to keep it',
    "warn  note.md: quote the title. YAML does not read 2026 as text",
    "warn  note.md: tags is not a list, so readers see one tag",
  ]);
});

test("compares index entries with descriptions when asked", () => {
  const files = { "index.md": `${index()}\n* [Note](note.md) - What it was.\n* [Other](other.md) - What it is.\n`, "note.md": note("description: What it is."), "other.md": note("description: What it is.", "[a](note.md)") };
  assert.deepEqual(check(files).findings, []);
  assert.deepEqual(check(files, "--drift").findings, ["warn  index.md:7: the entry for note.md differs from the description of that concept"]);
});

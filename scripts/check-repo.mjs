// Checks that hold before any application code exists: every repository path named in the
// docs and agent config points at a real file, every JSON file parses, every skill and agent
// has the frontmatter the tools need, and nothing carries AI attribution.
// Run: node scripts/check-repo.mjs

import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';

const ROOT = process.cwd();
const SKIPPED_DIRECTORIES = new Set(['.git', 'node_modules', 'dist', '.next', '.turbo']);
// Paths under these prefixes are checked. apps/, packages/ and scripts/ are not: the plans name files
// that the foundation has yet to create.
const CHECKED_PREFIXES = ['docs/', '.claude/', '.agents/', '.github/'];
const CHECKED_PLAN_PREFIXES = ['.rstack/plans/', '.rstack/bets/'];
// The attic keeps closed bets as written, including paths that have since moved.
const HISTORY_PREFIXES = ['.rstack/attic/'];
const PATH_IN_BACKTICKS = /`((?:\.{0,1}[A-Za-z0-9_-]+\/)+[A-Za-z0-9_.-]*)`/g;
const ATTRIBUTION = /co-authored-by:\s*claude|generated with \[?claude code/i;

const problems = [];

function walk(directory) {
  const files = [];
  for (const name of readdirSync(directory)) {
    if (SKIPPED_DIRECTORIES.has(name)) continue;
    const path = join(directory, name);
    const stats = statSync(path, { throwIfNoEntry: false });
    if (!stats) continue;
    if (stats.isDirectory()) files.push(...walk(path));
    else files.push(relative(ROOT, path));
  }
  return files;
}

function isChecked(path) {
  return [...CHECKED_PREFIXES, ...CHECKED_PLAN_PREFIXES].some((prefix) => path.startsWith(prefix));
}

function checkReferences(file, text) {
  if (HISTORY_PREFIXES.some((prefix) => file.startsWith(prefix))) return;
  for (const match of text.matchAll(PATH_IN_BACKTICKS)) {
    const path = match[1];
    const hasPlaceholder = /[<*]/.test(path) || path.includes('YYYY');
    if (hasPlaceholder || !isChecked(path)) continue;
    if (!existsSync(join(ROOT, path)))
      problems.push(`${file}: names \`${path}\`, which does not exist`);
  }
}

function checkFrontmatter(file, text, required) {
  const block = /^---\n([\s\S]*?)\n---/.exec(text);
  if (!block) {
    problems.push(`${file}: no frontmatter`);
    return;
  }
  for (const key of required) {
    if (!new RegExp(`^${key}:\\s*\\S`, 'm').test(block[1]))
      problems.push(`${file}: frontmatter has no ${key}`);
  }
}

const files = walk(ROOT);

for (const file of files) {
  const isMarkdown = file.endsWith('.md');
  const isJson = file.endsWith('.json');
  if (!isMarkdown && !isJson) continue;
  const text = readFileSync(join(ROOT, file), 'utf8');

  if (isJson) {
    try {
      JSON.parse(text);
    } catch (error) {
      problems.push(`${file}: does not parse as JSON (${error.message})`);
    }
    continue;
  }

  checkReferences(file, text);
  if (ATTRIBUTION.test(text) && file !== 'CLAUDE.md' && file !== 'AGENTS.md') {
    problems.push(`${file}: carries AI attribution`);
  }
  if (/^\.claude\/skills\/[^/]+\/SKILL\.md$/.test(file))
    checkFrontmatter(file, text, ['name', 'description']);
  if (/^\.claude\/agents\/[^/]+\.md$/.test(file))
    checkFrontmatter(file, text, ['name', 'description', 'tools']);
  if (/^\.claude\/commands\/[^/]+\.md$/.test(file)) checkFrontmatter(file, text, ['description']);
}

for (const plan of ['release-1', 'release-2', 'release-3', 'release-4', 'release-5', 'release-6']) {
  if (!existsSync(join(ROOT, '.rstack/plans', `${plan}.md`)))
    problems.push(`.rstack/plans/${plan}.md is missing`);
}

if (problems.length > 0) {
  process.stderr.write(
    `${problems.length} problem(s):\n${problems.map((problem) => `  - ${problem}`).join('\n')}\n`,
  );
  process.exit(1);
}
process.stdout.write(`Repository checks passed across ${files.length} files.\n`);

// Fails `pnpm check` when a package.json breaks .claude/rules/dependencies.md: a package that is not
// on .claude/allowed-deps.json, a version range instead of an exact version, a development-only
// package listed as a run-time dependency, or a pinned package past its pin.
// Run: node scripts/check-deps.mjs

import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

const WORKSPACE_SCOPE = '@revora/';
const WORKSPACE_VERSION = 'workspace:*';
const EXACT_VERSION = /^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$/;
const WORKSPACE_DIRECTORIES = ['apps', 'packages'];
const RUNTIME_SECTIONS = ['dependencies', 'optionalDependencies'];
const ALL_SECTIONS = [...RUNTIME_SECTIONS, 'devDependencies', 'peerDependencies'];

// Prisma 7 has no MongoDB connector. TypeScript is held where typescript-eslint supports it.
// Each pin is also recorded, with its reason, in .claude/allowed-deps.json.
export const PINNED_MAJOR_VERSIONS = { prisma: 6, '@prisma/client': 6, typescript: 6 };

/**
 * Lists every rule a set of manifests breaks.
 * @param {{ manifests: { path: string, json: Record<string, unknown> }[], allowlist: { runtime?: Record<string, string>, development?: Record<string, string> } }} input
 * @returns {string[]} one readable problem per broken rule
 */
export function findDependencyProblems({ manifests, allowlist }) {
  const runtimeNames = new Set(Object.keys(allowlist.runtime ?? {}));
  const developmentNames = new Set(Object.keys(allowlist.development ?? {}));
  const problems = [];

  for (const { path, json } of manifests) {
    for (const section of ALL_SECTIONS) {
      const entries = Object.entries(json[section] ?? {});
      for (const [name, version] of entries) {
        const where = `${path}: ${section}.${name}`;
        if (name.startsWith(WORKSPACE_SCOPE)) {
          if (version !== WORKSPACE_VERSION)
            problems.push(`${where} must be "${WORKSPACE_VERSION}"`);
          continue;
        }
        if (!runtimeNames.has(name) && !developmentNames.has(name)) {
          problems.push(`${where} is not on .claude/allowed-deps.json`);
          continue;
        }
        if (RUNTIME_SECTIONS.includes(section) && !runtimeNames.has(name)) {
          problems.push(`${where} is development-only and cannot be a run-time dependency`);
        }
        if (section !== 'peerDependencies' && !EXACT_VERSION.test(String(version))) {
          problems.push(`${where} must be an exact version, not "${version}"`);
          continue;
        }
        const pinnedMajor = PINNED_MAJOR_VERSIONS[name];
        if (pinnedMajor !== undefined && !String(version).startsWith(`${pinnedMajor}.`)) {
          problems.push(`${where} is pinned to ${pinnedMajor}.x, found "${version}"`);
        }
      }
    }
  }
  return problems;
}

function readJson(path) {
  return JSON.parse(readFileSync(path, 'utf8'));
}

function findManifestPaths(root) {
  const paths = ['package.json'];
  for (const directory of WORKSPACE_DIRECTORIES) {
    if (!existsSync(join(root, directory))) continue;
    for (const name of readdirSync(join(root, directory))) {
      const manifest = join(directory, name, 'package.json');
      if (existsSync(join(root, manifest))) paths.push(manifest.replaceAll('\\', '/'));
    }
  }
  return paths;
}

function main() {
  const root = process.cwd();
  const allowlist = readJson(join(root, '.claude/allowed-deps.json'));
  const manifests = findManifestPaths(root).map((path) => ({
    path,
    json: readJson(join(root, path)),
  }));
  const problems = findDependencyProblems({ manifests, allowlist });
  if (problems.length > 0) {
    process.stderr.write(
      `${problems.length} dependency problem(s):\n${problems.map((problem) => `  - ${problem}`).join('\n')}\n`,
    );
    process.exit(1);
  }
  process.stdout.write(`Dependency check passed across ${manifests.length} package.json files.\n`);
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main();

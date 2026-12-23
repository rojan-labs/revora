import { describe, expect, it } from 'vitest';
import { findDependencyProblems } from './check-deps.mjs';

const allowlist = {
  runtime: { zod: 'Validation', '@prisma/client': 'Database client' },
  development: { vitest: 'Tests', prisma: 'Schema tooling', typescript: 'Type checker' },
};

function check(json) {
  return findDependencyProblems({
    manifests: [{ path: 'packages/sample/package.json', json }],
    allowlist,
  });
}

describe('findDependencyProblems', () => {
  it('accepts allowlisted packages at exact versions in the right sections', () => {
    expect(
      check({
        dependencies: { zod: '4.1.0', '@prisma/client': '6.19.0', '@revora/shared': 'workspace:*' },
        devDependencies: { vitest: '5.1.2', prisma: '6.19.0', typescript: '6.0.3' },
      }),
    ).toEqual([]);
  });

  it('refuses a package that is not on the allowlist', () => {
    expect(check({ dependencies: { 'left-pad': '1.3.0' } })).toEqual([
      'packages/sample/package.json: dependencies.left-pad is not on .claude/allowed-deps.json',
    ]);
  });

  it.each(['^4.1.0', '~4.1.0', '>=4', '4.x', 'latest', '*'])(
    'refuses the version range %s',
    (range) => {
      expect(check({ dependencies: { zod: range } })).toEqual([
        `packages/sample/package.json: dependencies.zod must be an exact version, not "${range}"`,
      ]);
    },
  );

  it.each(['dependencies', 'optionalDependencies'])(
    'refuses a development-only package in %s',
    (section) => {
      expect(check({ [section]: { vitest: '5.1.2' } })).toEqual([
        `packages/sample/package.json: ${section}.vitest is development-only and cannot be a run-time dependency`,
      ]);
    },
  );

  it.each([
    ['prisma', '7.0.0', 6],
    ['@prisma/client', '7.1.0', 6],
    ['typescript', '7.1.2', 6],
  ])('refuses %s at %s, past its pin', (name, version, major) => {
    const section = name === '@prisma/client' ? 'dependencies' : 'devDependencies';
    expect(check({ [section]: { [name]: version } })).toEqual([
      `packages/sample/package.json: ${section}.${name} is pinned to ${major}.x, found "${version}"`,
    ]);
  });

  it('refuses a workspace package that is not linked with workspace:*', () => {
    expect(check({ dependencies: { '@revora/shared': '1.0.0' } })).toEqual([
      'packages/sample/package.json: dependencies.@revora/shared must be "workspace:*"',
    ]);
  });
});

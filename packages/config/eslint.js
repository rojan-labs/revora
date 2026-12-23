// The shared ESLint config. Each app and package imports it from `@revora/config/eslint`.
// The rules here enforce .claude/rules/code-standards.md: no `any`, no ts-ignore, no console,
// no non-null `!`, and no inline `eslint-disable` (noInlineConfig makes such comments do nothing,
// and the unused-directive report turns them into errors).
import js from '@eslint/js';
import globals from 'globals';
import tseslint from 'typescript-eslint';

const IGNORED_PATHS = [
  '**/node_modules/**',
  '**/dist/**',
  '**/.next/**',
  '**/.turbo/**',
  '**/coverage/**',
  '**/*.gen.ts',
];

export default tseslint.config(
  { ignores: IGNORED_PATHS },
  {
    linterOptions: {
      noInlineConfig: true,
      reportUnusedDisableDirectives: 'error',
    },
  },
  js.configs.recommended,
  {
    files: ['**/*.{ts,tsx,mts,cts}'],
    extends: [tseslint.configs.strictTypeChecked],
    languageOptions: {
      parserOptions: { projectService: true },
    },
    rules: {
      '@typescript-eslint/no-explicit-any': 'error',
      '@typescript-eslint/no-non-null-assertion': 'error',
      '@typescript-eslint/ban-ts-comment': [
        'error',
        { 'ts-ignore': true, 'ts-nocheck': true, 'ts-expect-error': 'allow-with-description' },
      ],
      '@typescript-eslint/consistent-type-imports': 'error',
    },
  },
  {
    files: ['**/*.{js,mjs,cjs}'],
    languageOptions: { globals: globals.node },
  },
  {
    rules: {
      'no-console': 'error',
      eqeqeq: ['error', 'always'],
    },
  },
);

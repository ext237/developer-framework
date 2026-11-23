#!/usr/bin/env node
'use strict';

/** Check named and anonymous JavaScript or TypeScript function bodies. */
const fs = require('node:fs');
const path = require('node:path');
let ts;
try {
  ts = require(require.resolve('typescript', { paths: [process.cwd(), __dirname] }));
} catch {
  process.stderr.write('NOT VERIFIED: The approved TypeScript parser is unavailable.\n');
  process.stderr.write('Use the project-approved TypeScript dependency. Do not install packages without human approval.\n');
  process.exit(2);
}

const files = process.argv.slice(2);
if (files.length === 0) {
  process.stderr.write('NOT VERIFIED: No JavaScript or TypeScript files were supplied.\n');
  process.exit(2);
}
const functionKinds = new Set([
  ts.SyntaxKind.FunctionDeclaration,
  ts.SyntaxKind.FunctionExpression,
  ts.SyntaxKind.ArrowFunction,
  ts.SyntaxKind.MethodDeclaration,
  ts.SyntaxKind.Constructor,
  ts.SyntaxKind.GetAccessor,
  ts.SyntaxKind.SetAccessor,
]);
const branchKinds = new Set([
  ts.SyntaxKind.IfStatement,
  ts.SyntaxKind.ForStatement,
  ts.SyntaxKind.ForInStatement,
  ts.SyntaxKind.ForOfStatement,
  ts.SyntaxKind.WhileStatement,
  ts.SyntaxKind.DoStatement,
  ts.SyntaxKind.CaseClause,
  ts.SyntaxKind.CatchClause,
  ts.SyntaxKind.ConditionalExpression,
]);
const errors = [];
const warnings = [];
let functionCount = 0;

/** Count branches in a function without counting child function bodies. */
function countBranches(node, root) {
  if (node !== root && functionKinds.has(node.kind)) return 0;
  let result = branchKinds.has(node.kind) ? 1 : 0;
  ts.forEachChild(node, child => { result += countBranches(child, root); });
  return result;
}

/** Analyze all function-like nodes in one parsed source file. */
function inspect(file) {
  let source;
  try { source = fs.readFileSync(file, 'utf8'); }
  catch (error) { errors.push(`${file}: cannot read source: ${error.message}`); return; }
  const ext = path.extname(file).toLowerCase();
  const kind = ext === '.tsx' ? ts.ScriptKind.TSX : ext === '.jsx' ? ts.ScriptKind.JSX :
    ext === '.ts' || ext === '.mts' || ext === '.cts' ? ts.ScriptKind.TS : ts.ScriptKind.JS;
  const tree = ts.createSourceFile(file, source, ts.ScriptTarget.Latest, true, kind);
  if (tree.parseDiagnostics.length) {
    errors.push(`${file}: cannot analyze invalid syntax (${tree.parseDiagnostics.length} parse errors)`);
    return;
  }
  /** Visit a node and inspect every nested function independently. */
  function visit(node) {
    if (functionKinds.has(node.kind) && node.body) {
      functionCount += 1;
      const start = tree.getLineAndCharacterOfPosition(node.getStart(tree)).line + 1;
      const end = tree.getLineAndCharacterOfPosition(node.end - 1).line + 1;
      const lines = end - start + 1;
      const name = node.name?.getText(tree) || '(anonymous)';
      const label = `${file}:${start}: ${name} (${lines} lines)`;
      if (lines > 120) errors.push(`${label}: BLOCK: exceeds 120 lines`);
      else if (lines > 60) warnings.push(`${label}: REVIEW: exceeds 60 lines`);
      const branches = countBranches(node.body, node.body);
      if (branches > 15) warnings.push(`${label}: REVIEW: ${branches} branch points`);
    }
    ts.forEachChild(node, visit);
  }
  visit(tree);
}
files.forEach(inspect);
for (const error of errors) process.stderr.write(error + '\n');
for (const warning of warnings) process.stderr.write(warning + '\n');
process.stdout.write(`JS/TS STRUCTURE: ${files.length} files; ${functionCount} functions; ${errors.length} failures; ${warnings.length} warnings.\n`);
process.stdout.write('Size and branch counts are heuristics. Independent review is required.\n');
process.exit(errors.length ? 1 : 0);

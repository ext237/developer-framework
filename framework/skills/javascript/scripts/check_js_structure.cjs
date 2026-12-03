#!/usr/bin/env node
'use strict';

/**
 * Flags JavaScript and TypeScript functions that need a structure review.
 *
 * A flag is not a defect. It asks the author or reviewer to apply the code-design
 * skill: split out separable jobs, or document why the function stays whole.
 * A function is resolved when a comment directly above it, or above the statement
 * that declares it, contains "structure-reviewed: <reason>".
 *
 * Needs the project's "@babel/parser" package. Run from the project folder.
 * Exit codes: 0 = nothing unresolved, 1 = unresolved review items, 2 = error.
 */

const fs = require('node:fs');
const path = require('node:path');

const REVIEW_LINES = 60;
const REVIEW_BRANCHES = 15;
const REVIEW_NESTING = 3;
const EXTENSIONS = new Set(['.js', '.mjs', '.cjs', '.jsx', '.ts', '.mts', '.cts', '.tsx']);
const SKIP_DIRS = new Set(['node_modules', 'dist', 'build', 'vendor', 'coverage', '.git']);
const SKIP_KEYS = new Set(['loc', 'start', 'end', 'extra', 'leadingComments', 'trailingComments', 'innerComments']);
const REVIEWED = /structure-reviewed:\s*(\S.*?)\s*$/m;

const FUNCTION_TYPES = new Set([
    'FunctionDeclaration', 'FunctionExpression', 'ArrowFunctionExpression',
    'ClassMethod', 'ClassPrivateMethod', 'ObjectMethod',
]);
const BRANCH_TYPES = new Set([
    'IfStatement', 'ForStatement', 'ForInStatement', 'ForOfStatement', 'WhileStatement',
    'DoWhileStatement', 'CatchClause', 'ConditionalExpression',
]);
const NESTING_TYPES = new Set([
    'IfStatement', 'ForStatement', 'ForInStatement', 'ForOfStatement', 'WhileStatement',
    'DoWhileStatement', 'SwitchStatement', 'TryStatement',
]);
const OWNER_TYPES = new Set([
    'VariableDeclarator', 'VariableDeclaration', 'ExportNamedDeclaration', 'ExportDefaultDeclaration',
    'ObjectProperty', 'ClassProperty', 'ClassPrivateProperty', 'AssignmentExpression', 'ExpressionStatement',
]);

/** Loads the project's Babel parser, or returns null. */
function loadParser() {
    try {
        return require(require.resolve('@babel/parser', { paths: [process.cwd(), __dirname] }));
    } catch {
        return null;
    }
}

/** Returns the source files in the given files and folders. */
function sourceFiles(inputs) {
    const found = [];
    for (const input of inputs) {
        if (!fs.existsSync(input)) continue;
        if (fs.statSync(input).isFile()) {
            if (EXTENSIONS.has(path.extname(input).toLowerCase())) found.push(input);
            continue;
        }
        for (const entry of fs.readdirSync(input, { withFileTypes: true })) {
            if (entry.isDirectory() && SKIP_DIRS.has(entry.name)) continue;
            found.push(...sourceFiles([path.join(input, entry.name)]));
        }
    }
    return found;
}

/** Returns the child nodes of an AST node. */
function children(node) {
    const result = [];
    for (const [key, value] of Object.entries(node)) {
        if (SKIP_KEYS.has(key) || value === null || typeof value !== 'object') continue;
        for (const item of Array.isArray(value) ? value : [value]) {
            if (item && typeof item.type === 'string') result.push(item);
        }
    }
    return result;
}

/** Counts branch points and the deepest control nesting, without entering child functions. */
function measureBody(body) {
    let branches = 0;
    let nesting = 0;

    // Walk the tree and count branches and the deepest nesting.
    const walk = (node, parent, depth) => {
        if (FUNCTION_TYPES.has(node.type)) return;
        const isCase = node.type === 'SwitchCase' && node.test !== null;
        if (BRANCH_TYPES.has(node.type) || isCase) branches += 1;
        const elseIf = node.type === 'IfStatement' && parent?.type === 'IfStatement' && parent.alternate === node;
        const next = NESTING_TYPES.has(node.type) && !elseIf ? depth + 1 : depth;
        nesting = Math.max(nesting, next);
        for (const child of children(node)) walk(child, node, next);
    };
    for (const child of children(body)) walk(child, body, 0);
    return { branches, nesting };
}

/** Returns the structure-reviewed reason above the function or its declaring statement, or null. */
function reviewedReason(node, ancestors) {
    const candidates = [node];
    for (let i = ancestors.length - 1; i >= 0 && OWNER_TYPES.has(ancestors[i].type); i -= 1) {
        candidates.push(ancestors[i]);
    }
    for (const candidate of candidates) {
        for (const comment of candidate.leadingComments ?? []) {
            const match = REVIEWED.exec(comment.value.replace(/\*\/$/, ''));
            if (match) return match[1].replace(/\s*\*$/, '');
        }
    }
    return null;
}

/** Returns a readable name for a function node. */
function functionName(node, parent) {
    if (node.id?.name) return node.id.name;
    if (node.key?.name) return node.key.name;
    if (parent?.type === 'VariableDeclarator' && parent.id?.name) return parent.id.name;
    if (parent?.type === 'ObjectProperty' && parent.key?.name) return parent.key.name;
    return '(anonymous)';
}

/** Returns the review reasons for one function, or an empty list. */
function reviewReasons(node) {
    const length = node.loc.end.line - node.loc.start.line + 1;
    const { branches, nesting } = measureBody(node.body);
    const reasons = [];
    if (length > REVIEW_LINES) reasons.push(`${length} lines (over ${REVIEW_LINES})`);
    if (branches > REVIEW_BRANCHES) reasons.push(`${branches} branch points (over ${REVIEW_BRANCHES})`);
    if (nesting > REVIEW_NESTING) reasons.push(`nesting depth ${nesting} (over ${REVIEW_NESTING})`);
    return reasons;
}

/** Parses one file with the plugins its extension needs. */
function parseFile(parser, file) {
    const ext = path.extname(file).toLowerCase();
    const plugins = ['.ts', '.mts', '.cts'].includes(ext) ? ['typescript']
        : ext === '.tsx' ? ['typescript', 'jsx'] : ['jsx'];
    return parser.parse(fs.readFileSync(file, 'utf8'), { sourceType: 'unambiguous', plugins });
}

/** Checks each function in one file and adds the results to the lists. */
function checkFile(parser, file, results) {
    let ast;
    try {
        ast = parseFile(parser, file);
    } catch (error) {
        results.errors.push(`ERROR ${file}: cannot parse: ${error.message}`);
        return;
    }

    // Visit each function node and report the ones that need review.
    const visit = (node, ancestors) => {
        if (FUNCTION_TYPES.has(node.type) && node.body) {
            const reasons = reviewReasons(node);
            if (reasons.length > 0) {
                const name = functionName(node, ancestors[ancestors.length - 1]);
                const where = `${file}:${node.loc.start.line}: function ${name}: ${reasons.join(', ')}`;
                const reason = reviewedReason(node, ancestors);
                if (reason === null) results.unresolved.push(`REVIEW ${where}`);
                else results.resolved.push(`REVIEWED ${where}: ${reason}`);
            }
        }
        for (const child of children(node)) visit(child, [...ancestors, node]);
    };
    visit(ast.program, []);
}

/** Scans the paths, prints the review items, and returns the exit code. */
function main(inputs) {
    const parser = loadParser();
    if (parser === null) {
        process.stderr.write('ERROR The "@babel/parser" package is not installed in this project.\n');
        process.stderr.write('Ask the project owner to approve: npm install --save-dev @babel/parser\n');
        return 2;
    }
    const files = sourceFiles(inputs);
    const results = { unresolved: [], resolved: [], errors: [] };
    if (files.length === 0) results.errors.push('ERROR No JavaScript or TypeScript files found in the supplied paths.');
    for (const file of files) checkFile(parser, file, results);
    for (const message of [...results.errors, ...results.unresolved, ...results.resolved]) {
        process.stderr.write(`${message}\n`);
    }
    process.stdout.write(`JS STRUCTURE: ${files.length} files; ${results.unresolved.length} need review; `
        + `${results.resolved.length} reviewed; ${results.errors.length} errors.\n`);
    if (results.unresolved.length > 0) {
        process.stdout.write('For each REVIEW: split out separable jobs (see the code-design skill), or add\n'
            + '"structure-reviewed: <reason>" to a comment directly above the function.\n');
    }
    if (results.errors.length > 0) return 2;
    return results.unresolved.length > 0 ? 1 : 0;
}

process.exitCode = main(process.argv.slice(2).length > 0 ? process.argv.slice(2) : ['.']);

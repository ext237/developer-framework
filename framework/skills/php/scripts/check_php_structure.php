<?php

// SPDX-FileCopyrightText: 2026 Joe Lippeatt
// SPDX-License-Identifier: MIT
// Source: https://github.com/ext237/developer-framework
// Keep these lines in each copy of this file.

declare(strict_types=1);

/**
 * Flags PHP functions that need a structure review.
 *
 * A flag is not a defect. It asks the author or reviewer to apply the code-design
 * skill: split out separable jobs, or document why the function stays whole.
 * A function is resolved when its DocBlock or a comment directly above it contains
 * "structure-reviewed: <reason>".
 *
 * Exit codes: 0 = nothing unresolved, 1 = unresolved review items, 2 = error.
 */
final class PhpStructureCheck
{
    private const REVIEW_LINES = 60;
    private const REVIEW_BRANCHES = 15;
    private const REVIEW_NESTING = 3;

    private const CONTROL_TOKENS = [
        T_IF, T_ELSEIF, T_ELSE, T_FOR, T_FOREACH, T_WHILE, T_DO, T_SWITCH, T_TRY, T_CATCH, T_FINALLY,
    ];
    private const BRANCH_TOKENS = [T_IF, T_ELSEIF, T_FOR, T_FOREACH, T_WHILE, T_DO, T_CASE, T_CATCH];
    private const SKIP_BEFORE_FUNCTION = [
        T_WHITESPACE, T_PUBLIC, T_PROTECTED, T_PRIVATE, T_STATIC, T_FINAL, T_ABSTRACT,
    ];

    /** Returns a token's raw text. */
    private static function text(array|string $token): string
    {
        return is_array($token) ? $token[1] : $token;
    }

    /** Returns PHP files under a path, excluding generated and vendor directories. */
    private static function files(string $location): array
    {
        if (is_file($location)) {
            return str_ends_with($location, '.php') ? [$location] : [];
        }
        if (!is_dir($location)) {
            throw new RuntimeException("Missing PHP source path: {$location}");
        }
        $files = [];
        $walker = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($location));
        foreach ($walker as $entry) {
            $path = $entry->getPathname();
            if (!$entry->isFile() || !str_ends_with($path, '.php')) {
                continue;
            }
            if (preg_match('~(^|/)(vendor|node_modules|build|dist|\.git)(/|$)~', str_replace('\\', '/', $path))) {
                continue;
            }
            $files[] = $path;
        }
        return $files;
    }

    /** Returns the reviewed reason from comments directly above a function, or null. */
    private static function reviewedReason(array $tokens, int $functionIndex): ?string
    {
        for ($i = $functionIndex - 1; $i >= 0; $i--) {
            $token = $tokens[$i];
            if ($token === ']') {
                $i = self::attributeStart($tokens, $i);
                continue;
            }
            if (!is_array($token)) {
                return null;
            }
            if (in_array($token[0], [T_COMMENT, T_DOC_COMMENT], true)) {
                if (preg_match('~structure-reviewed:\s*(\S[^\r\n*]*)~', $token[1], $match)) {
                    return trim($match[1]);
                }
                continue;
            }
            if (!in_array($token[0], self::SKIP_BEFORE_FUNCTION, true)) {
                return null;
            }
        }
        return null;
    }

    /** Returns the index of the "#[" token that opens the attribute ending at $end. */
    private static function attributeStart(array $tokens, int $end): int
    {
        $depth = 0;
        for ($i = $end; $i >= 0; $i--) {
            $token = $tokens[$i];
            if ($token === ']') {
                $depth++;
            } elseif ($token === '[') {
                $depth--;
            } elseif (is_array($token) && $token[0] === T_ATTRIBUTE && --$depth === 0) {
                return $i;
            }
        }
        return 0;
    }

    /** Returns the function's name and the index of its body's opening brace, or null for no body. */
    private static function findBody(array $tokens, int $start): ?array
    {
        $name = '(anonymous)';
        $parameterOpened = false;
        $parameterDepth = 0;
        $total = count($tokens);
        for ($i = $start + 1; $i < $total; $i++) {
            $token = $tokens[$i];
            $value = self::text($token);
            if (!$parameterOpened && is_array($token) && $token[0] === T_STRING && $name === '(anonymous)') {
                $name = $value;
            }
            if ($value === '(') {
                $parameterOpened = true;
                $parameterDepth++;
            } elseif ($value === ')') {
                $parameterDepth--;
            }
            if ($parameterOpened && $parameterDepth === 0 && $value === '{') {
                return ['name' => $name, 'body' => $i];
            }
            if ($parameterOpened && $parameterDepth === 0 && $value === ';') {
                return null;
            }
        }
        return null;
    }

    /**
     * Returns the body's end index, branch count, and deepest control-structure nesting.
     *
     * Each open brace is recorded as 'control' (opened by if, foreach, try, and similar)
     * or 'other' (closures, match, string interpolation). Nesting counts only control braces.
     */
    private static function measureBody(array $tokens, int $bodyStart): ?array
    {
        $braces = [];
        $parens = 0;
        $pendingAt = null; // Paren depth at which a control keyword waits for its block.
        $branches = 0;
        $nesting = 0;
        $total = count($tokens);
        for ($i = $bodyStart; $i < $total; $i++) {
            $token = $tokens[$i];
            $value = self::text($token);
            $id = is_array($token) ? $token[0] : null;
            if (in_array($id, self::BRANCH_TOKENS, true)) {
                $branches++;
            }
            if (in_array($id, self::CONTROL_TOKENS, true)) {
                $pendingAt = $parens;
            }
            if ($value === '(' || $value === ')') {
                $parens += $value === '(' ? 1 : -1;
            } elseif ($value === '{' || in_array($id, [T_CURLY_OPEN, T_DOLLAR_OPEN_CURLY_BRACES], true)) {
                $isControl = $i !== $bodyStart && $value === '{' && $pendingAt === $parens;
                $braces[] = $isControl ? 'control' : 'other';
                if ($isControl) {
                    $pendingAt = null;
                    $nesting = max($nesting, count(array_keys($braces, 'control', true)));
                }
            } elseif ($value === '}') {
                array_pop($braces);
                if ($braces === []) {
                    return ['end' => $i, 'branches' => $branches, 'nesting' => $nesting];
                }
            } elseif (($value === ';' || $value === ':') && $pendingAt === $parens) {
                $pendingAt = null; // Braceless or alternative-syntax control structure.
            }
        }
        return null;
    }

    /** Returns [unresolved, resolved] review lines for one file. */
    private static function inspect(string $file): array
    {
        $source = file_get_contents($file);
        if ($source === false) {
            throw new RuntimeException("Cannot read PHP file: {$file}");
        }
        $tokens = token_get_all($source, TOKEN_PARSE);
        $lines = [];
        $line = 1;
        foreach ($tokens as $index => $token) {
            $lines[$index] = $line;
            $line += substr_count(self::text($token), "\n");
        }

        $unresolved = [];
        $resolved = [];
        foreach ($tokens as $index => $token) {
            if (!is_array($token) || $token[0] !== T_FUNCTION) {
                continue;
            }
            $head = self::findBody($tokens, $index);
            $body = $head === null ? null : self::measureBody($tokens, $head['body']);
            if ($body === null) {
                continue;
            }
            $found = $head + $body;
            $length = $lines[$found['end']] - $lines[$index] + 1;
            $reasons = [];
            if ($length > self::REVIEW_LINES) {
                $reasons[] = "{$length} lines (over " . self::REVIEW_LINES . ')';
            }
            if ($found['branches'] > self::REVIEW_BRANCHES) {
                $reasons[] = "{$found['branches']} branch points (over " . self::REVIEW_BRANCHES . ')';
            }
            if ($found['nesting'] > self::REVIEW_NESTING) {
                $reasons[] = "nesting depth {$found['nesting']} (over " . self::REVIEW_NESTING . ')';
            }
            if ($reasons === []) {
                continue;
            }
            $where = "{$file}:{$lines[$index]}: function {$found['name']}: " . implode(', ', $reasons);
            $reviewed = self::reviewedReason($tokens, $index);
            if ($reviewed === null) {
                $unresolved[] = "REVIEW {$where}";
            } else {
                $resolved[] = "REVIEWED {$where}: {$reviewed}";
            }
        }
        return [$unresolved, $resolved];
    }

    /** Scans the paths and prints review items. */
    public static function run(array $paths): int
    {
        $unresolved = [];
        $resolved = [];
        $errors = [];
        $count = 0;
        foreach ($paths as $path) {
            try {
                foreach (self::files($path) as $file) {
                    $count++;
                    [$open, $done] = self::inspect($file);
                    array_push($unresolved, ...$open);
                    array_push($resolved, ...$done);
                }
            } catch (Throwable $error) {
                $errors[] = "ERROR {$error->getMessage()}";
            }
        }
        if ($count === 0 && $errors === []) {
            $errors[] = 'ERROR No PHP source files found in the supplied paths.';
        }
        foreach ([...$errors, ...$unresolved, ...$resolved] as $message) {
            fwrite(STDERR, $message . PHP_EOL);
        }
        echo "PHP STRUCTURE: {$count} files; " . count($unresolved) . ' need review; '
            . count($resolved) . ' reviewed; ' . count($errors) . " errors.\n";
        if ($unresolved !== []) {
            echo "For each REVIEW: split out separable jobs (see the code-design skill), or add\n"
                . "\"structure-reviewed: <reason>\" to the function's DocBlock.\n";
        }
        if ($errors !== []) {
            return 2;
        }
        return $unresolved === [] ? 0 : 1;
    }
}

exit(PhpStructureCheck::run(array_slice($argv, 1) ?: ['.']));

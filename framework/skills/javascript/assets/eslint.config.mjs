// ESLint flat config for browser ES modules.
// For TypeScript, install typescript-eslint and add its recommended config.
import js from "@eslint/js";
import globals from "globals";

export default [

    // Folders with built or generated files.
    { ignores: ["dist/", "build/", "coverage/"] },

    // The recommended ESLint rules.
    js.configs.recommended,

    // Browser modules, plus stricter rules for equality and eval.
    {
        languageOptions: {
            ecmaVersion: "latest",
            sourceType: "module",
            globals: { ...globals.browser },
        },
        rules: {
            eqeqeq: ["error", "always"],
            "no-var": "error",
            "prefer-const": "error",
            "no-eval": "error",
            "no-implied-eval": "error",
            "no-new-func": "error",
        },
    },
];

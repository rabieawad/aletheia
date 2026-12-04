// REBUILT (infrastructure only) — redirects the ORIGINAL worker's import of its old file name (see preprocessor-fixes.mjs).
export async function resolve(specifier, context, nextResolve) {
    if (specifier === "./dolos-preprocessor.mjs" && context.parentURL?.endsWith("/aletheia-preprocessor.worker.mjs")) {
        return nextResolve("./aletheia-preprocessor.mjs", context);
    }
    return nextResolve(specifier, context);
}

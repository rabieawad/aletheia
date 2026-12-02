// Module resolve hook. The original aletheia-preprocessor.worker.mjs still imports
// "./dolos-preprocessor.mjs", the file's name before the authors renamed it. Instead of
// editing or symlinking inside the original folder, we redirect that one import here.
export async function resolve(specifier, context, nextResolve) {
    if (
        specifier === "./dolos-preprocessor.mjs" &&
        context.parentURL &&
        context.parentURL.endsWith("/aletheia-preprocessor.worker.mjs")
    ) {
        return nextResolve("./aletheia-preprocessor.mjs", context);
    }
    return nextResolve(specifier, context);
}

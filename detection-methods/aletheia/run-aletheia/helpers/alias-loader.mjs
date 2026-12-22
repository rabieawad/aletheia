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
    // The preprocessor's Bun.serve polyfill: wrapped so the pipeline can save each pseudo-bundle it returns
    // (detection-methods/aletheia/run-aletheia/helpers/bun-serve-capture.mjs; it behaves like the original unless ALETHEIA_PSEUDOBUNDLE_DIR is set).
    if (
        specifier === "../bun-serve.mjs" &&
        context.parentURL &&
        context.parentURL.endsWith("/aletheia-preprocessor.mjs")
    ) {
        return { url: new URL("./bun-serve-capture.mjs", import.meta.url).href, shortCircuit: true };
    }
    // The preprocessor's file selection: wrapped so the pipeline can record which files each pseudo-bundle is made of
    // (detection-methods/aletheia/run-aletheia/helpers/file-selector-capture.mjs; it behaves like the original unless ALETHEIA_SELECTION_DIR is set).
    if (
        specifier === "../file-selector.mjs" &&
        context.parentURL &&
        context.parentURL.endsWith("/aletheia-preprocessor.mjs")
    ) {
        return { url: new URL("./file-selector-capture.mjs", import.meta.url).href, shortCircuit: true };
    }
    return nextResolve(specifier, context);
}

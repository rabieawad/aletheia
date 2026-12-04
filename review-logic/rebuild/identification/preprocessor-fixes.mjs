// REBUILT (infrastructure only) — loaded before the ORIGINAL preprocessor and its worker processes:
//   NODE_OPTIONS="--import ./identification/preprocessor-fixes.mjs" node identification/start-preprocessor.mjs
// - defines wrapJson() (logic, see wrapjson.mjs);
// - the ORIGINAL worker imports "./dolos-preprocessor.mjs", the preprocessor's name before the authors renamed it;
//   preprocessor-loader.mjs points that one import to aletheia-preprocessor.mjs. No original code is changed.
import { register } from "node:module";

import "./wrapjson.mjs";

register("./preprocessor-loader.mjs", import.meta.url);

"""Run an ORIGINAL script unchanged, optionally rewriting its npm registry host.

The original local_version_fetcher.py hard-codes https://registry.npmjs.com. Some networks
(proxies, mirrors, HPC firewalls) only allow another host, e.g. https://registry.npmjs.org.
If ALETHEIA_NPM_REGISTRY is set, requests to registry.npmjs.com are redirected to it at runtime.
Usage: python run_with_registry.py <original_script.py> [args...]
"""
import os
import runpy
import sys

registry = os.getenv("ALETHEIA_NPM_REGISTRY", "").rstrip("/")
if registry and registry != "https://registry.npmjs.com":
    import requests

    _orig_get = requests.get

    def _get(url, *args, **kwargs):
        if isinstance(url, str) and url.startswith("https://registry.npmjs.com"):
            url = registry + url[len("https://registry.npmjs.com"):]
        return _orig_get(url, *args, **kwargs)

    requests.get = _get

script = sys.argv[1]
sys.argv = sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
runpy.run_path(script, run_name="__main__")

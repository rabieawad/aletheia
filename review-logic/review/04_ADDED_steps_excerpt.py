# EXCERPT from pipeline/aletheia_pipeline/steps.py: only the functions truth_pairs, packages_in_bundle.
# The rest of that file is glue that calls the original scripts.

def truth_pairs(meta: dict) -> list[tuple[str, str]]:
    """(package, version) from pnpm ground truth, split like common.parse_pnpm_names."""
    out = set()
    for name in meta.get("groundTruth", []):
        for comp in name.split("_"):
            if "@" in comp:
                p = comp.replace("+", "/")
                pkg, ver = p.rsplit("@", 1)
                if pkg:
                    out.add((pkg, ver))
    return sorted(out)


def packages_in_bundle(meta: dict) -> list[str]:
    """Package names for no-compartment matching: pnpm ground truth (as the original no_compartments
    endpoint), otherwise npm names from the source map paths."""
    pkgs = {p for p, _ in truth_pairs(meta)}
    if not pkgs:
        pkgs = {p for p in meta.get("npmLibraries", []) if p and not p.startswith(".")}
    return sorted(pkgs)

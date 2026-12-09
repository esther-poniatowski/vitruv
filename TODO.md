# Vitruv task list

- [ ] Report under `agnostic/dependent-name` a dependent named inside a compound identifier, such as `GNOMON_ROOT`, `GnomonView` or `gnomon-view`. Split each identifier on `_`, `-` and changes of case, and match each part against the names of the dependents
- [ ] Report the dynamic imports of a module, such as `importlib.import_module("anagraphe.cli")`, under `agnostic/internal-import`; the rule reads only import statements
- [ ] Report one finding per statement under `agnostic/internal-import`. A `from M import N` of a private module reports both `M` and `M.N`, whereas `reads/undeclared-dependency` removes duplicates by position
- [ ] Admit several implementations under `through` for one format used by one tool. The key takes one implementation per format today

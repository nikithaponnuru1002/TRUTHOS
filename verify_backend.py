import pathlib
import importlib.util
import sys

path = pathlib.Path('backend.py').resolve()
spec = importlib.util.spec_from_file_location('backend', path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
print('module_loaded', module.__name__)
print('has_helper', hasattr(module, 'normalize_gemini_evidence'))
if hasattr(module, 'normalize_gemini_evidence'):
    print(module.normalize_gemini_evidence({}))

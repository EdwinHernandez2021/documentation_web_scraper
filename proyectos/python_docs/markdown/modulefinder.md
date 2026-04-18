# `modulefinder` â Find modules used by a script[Â¶](#module-modulefinder "Link to this heading")

**Source code:** [Lib/modulefinder.py](https://github.com/python/cpython/tree/3.14/Lib/modulefinder.py)

---

This module provides a [`ModuleFinder`](#modulefinder.ModuleFinder "modulefinder.ModuleFinder") class that can be used to determine
the set of modules imported by a script. `modulefinder.py` can also be run as
a script, giving the filename of a Python script as its argument, after which a
report of the imported modules will be printed.

modulefinder.AddPackagePath(*pkg\_name*, *path*)[Â¶](#modulefinder.AddPackagePath "Link to this definition")
:   Record that the package named *pkg\_name* can be found in the specified *path*.

modulefinder.ReplacePackage(*oldname*, *newname*)[Â¶](#modulefinder.ReplacePackage "Link to this definition")
:   Allows specifying that the module named *oldname* is in fact the package named
    *newname*.

*class* modulefinder.ModuleFinder(*path=None*, *debug=0*, *excludes=[]*, *replace\_paths=[]*)[Â¶](#modulefinder.ModuleFinder "Link to this definition")
:   This class provides [`run_script()`](#modulefinder.ModuleFinder.run_script "modulefinder.ModuleFinder.run_script") and [`report()`](#modulefinder.ModuleFinder.report "modulefinder.ModuleFinder.report") methods to determine
    the set of modules imported by a script. *path* can be a list of directories to
    search for modules; if not specified, `sys.path` is used. *debug* sets the
    debugging level; higher values make the class print debugging messages about
    what itâs doing. *excludes* is a list of module names to exclude from the
    analysis. *replace\_paths* is a list of `(oldpath, newpath)` tuples that will
    be replaced in module paths.

    report()[Â¶](#modulefinder.ModuleFinder.report "Link to this definition")
    :   Print a report to standard output that lists the modules imported by the
        script and their paths, as well as modules that are missing or seem to be
        missing.

    run\_script(*pathname*)[Â¶](#modulefinder.ModuleFinder.run_script "Link to this definition")
    :   Analyze the contents of the *pathname* file, which must contain Python
        code.

    modules[Â¶](#modulefinder.ModuleFinder.modules "Link to this definition")
    :   A dictionary mapping module names to modules. See
        [Example usage of ModuleFinder](#modulefinder-example).

## Example usage of [`ModuleFinder`](#modulefinder.ModuleFinder "modulefinder.ModuleFinder")[Â¶](#example-usage-of-modulefinder "Link to this heading")

The script that is going to get analyzed later on (bacon.py):

```
import re, itertools

try:
    import baconhameggs
except ImportError:
    pass

try:
    import guido.python.ham
except ImportError:
    pass
```

The script that will output the report of bacon.py:

```
from modulefinder import ModuleFinder

finder = ModuleFinder()
finder.run_script('bacon.py')

print('Loaded modules:')
for name, mod in finder.modules.items():
    print('%s: ' % name, end='')
    print(','.join(list(mod.globalnames.keys())[:3]))

print('-'*50)
print('Modules not imported:')
print('\n'.join(finder.badmodules.keys()))
```

Sample output (may vary depending on the architecture):

```
Loaded modules:
_types:
copyreg:  _inverted_registry,_slotnames,__all__
re._compiler:  isstring,_sre,_optimize_unicode
_sre:
re._constants:  REPEAT_ONE,makedict,AT_END_LINE
sys:
re:  __module__,finditer,_expand
itertools:
__main__:  re,itertools,baconhameggs
re._parser:  _PATTERNENDERS,SRE_FLAG_UNICODE
array:
types:  __module__,IntType,TypeType
---------------------------------------------------
Modules not imported:
guido.python.ham
baconhameggs
```
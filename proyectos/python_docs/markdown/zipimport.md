# `zipimport` â Import modules from Zip archives[Â¶](#module-zipimport "Link to this heading")

**Source code:** [Lib/zipimport.py](https://github.com/python/cpython/tree/3.14/Lib/zipimport.py)

---

This module adds the ability to import Python modules (`*.py`,
`*.pyc`) and packages from ZIP-format archives. It is usually not
needed to use the `zipimport` module explicitly; it is automatically used
by the built-in [`import`](../reference/simple_stmts.html#import) mechanism for [`sys.path`](sys.html#sys.path "sys.path") items that are paths
to ZIP archives.

Typically, [`sys.path`](sys.html#sys.path "sys.path") is a list of directory names as strings. This module
also allows an item of `sys.path` to be a string naming a ZIP file archive.
The ZIP archive can contain a subdirectory structure to support package imports,
and a path within the archive can be specified to only import from a
subdirectory. For example, the path `example.zip/lib/` would only
import from the `lib/` subdirectory within the archive.

Any files may be present in the ZIP archive, but importers are only invoked for
`.py` and `.pyc` files. ZIP import of dynamic modules
(`.pyd`, `.so`) is disallowed. Note that if an archive only contains
`.py` files, Python will not attempt to modify the archive by adding the
corresponding `.pyc` file, meaning that if a ZIP archive
doesnât contain `.pyc` files, importing may be rather slow.

Changed in version 3.13: ZIP64 is supported

Changed in version 3.8: Previously, ZIP archives with an archive comment were not supported.

See also

[PKZIP Application Note](https://pkware.cachefly.net/webdocs/casestudies/APPNOTE.TXT)
:   Documentation on the ZIP file format by Phil Katz, the creator of the format and
    algorithms used.

[**PEP 273**](https://peps.python.org/pep-0273/) - Import Modules from Zip Archives
:   Written by James C. Ahlstrom, who also provided an implementation. Python 2.3
    follows the specification in [**PEP 273**](https://peps.python.org/pep-0273/), but uses an implementation written by Just
    van Rossum that uses the import hooks described in [**PEP 302**](https://peps.python.org/pep-0302/).

[`importlib`](importlib.html#module-importlib "importlib: The implementation of the import machinery.") - The implementation of the import machinery
:   Package providing the relevant protocols for all importers to
    implement.

This module defines an exception:

*exception* zipimport.ZipImportError[Â¶](#zipimport.ZipImportError "Link to this definition")
:   Exception raised by zipimporter objects. Itâs a subclass of [`ImportError`](exceptions.html#ImportError "ImportError"),
    so it can be caught as `ImportError`, too.

## zipimporter Objects[Â¶](#zipimporter-objects "Link to this heading")

[`zipimporter`](#zipimport.zipimporter "zipimport.zipimporter") is the class for importing ZIP files.

*class* zipimport.zipimporter(*archivepath*)[Â¶](#zipimport.zipimporter "Link to this definition")
:   Create a new zipimporter instance. *archivepath* must be a path to a ZIP
    file, or to a specific path within a ZIP file. For example, an *archivepath*
    of `foo/bar.zip/lib` will look for modules in the `lib` directory
    inside the ZIP file `foo/bar.zip` (provided that it exists).

    [`ZipImportError`](#zipimport.ZipImportError "zipimport.ZipImportError") is raised if *archivepath* doesnât point to a valid ZIP
    archive.

    Changed in version 3.12: Methods `find_loader()` and `find_module()`, deprecated in 3.10 are
    now removed. Use [`find_spec()`](#zipimport.zipimporter.find_spec "zipimport.zipimporter.find_spec") instead.

    create\_module(*spec*)[Â¶](#zipimport.zipimporter.create_module "Link to this definition")
    :   Implementation of [`importlib.abc.Loader.create_module()`](importlib.html#importlib.abc.Loader.create_module "importlib.abc.Loader.create_module") that returns
        [`None`](constants.html#None "None") to explicitly request the default semantics.

        Added in version 3.10.

    exec\_module(*module*)[Â¶](#zipimport.zipimporter.exec_module "Link to this definition")
    :   Implementation of [`importlib.abc.Loader.exec_module()`](importlib.html#importlib.abc.Loader.exec_module "importlib.abc.Loader.exec_module").

        Added in version 3.10.

    find\_spec(*fullname*, *target=None*)[Â¶](#zipimport.zipimporter.find_spec "Link to this definition")
    :   An implementation of [`importlib.abc.PathEntryFinder.find_spec()`](importlib.html#importlib.abc.PathEntryFinder.find_spec "importlib.abc.PathEntryFinder.find_spec").

        Added in version 3.10.

    get\_code(*fullname*)[Â¶](#zipimport.zipimporter.get_code "Link to this definition")
    :   Return the code object for the specified module. Raise
        [`ZipImportError`](#zipimport.ZipImportError "zipimport.ZipImportError") if the module couldnât be imported.

    get\_data(*pathname*)[Â¶](#zipimport.zipimporter.get_data "Link to this definition")
    :   Return the data associated with *pathname*. Raise [`OSError`](exceptions.html#OSError "OSError") if the
        file wasnât found.

        Changed in version 3.3: [`IOError`](exceptions.html#IOError "IOError") used to be raised, it is now an alias of [`OSError`](exceptions.html#OSError "OSError").

    get\_filename(*fullname*)[Â¶](#zipimport.zipimporter.get_filename "Link to this definition")
    :   Return the value `__file__` would be set to if the specified module
        was imported. Raise [`ZipImportError`](#zipimport.ZipImportError "zipimport.ZipImportError") if the module couldnât be
        imported.

        Added in version 3.1.

    get\_source(*fullname*)[Â¶](#zipimport.zipimporter.get_source "Link to this definition")
    :   Return the source code for the specified module. Raise
        [`ZipImportError`](#zipimport.ZipImportError "zipimport.ZipImportError") if the module couldnât be found, return
        [`None`](constants.html#None "None") if the archive does contain the module, but has no source
        for it.

    is\_package(*fullname*)[Â¶](#zipimport.zipimporter.is_package "Link to this definition")
    :   Return `True` if the module specified by *fullname* is a package. Raise
        [`ZipImportError`](#zipimport.ZipImportError "zipimport.ZipImportError") if the module couldnât be found.

    load\_module(*fullname*)[Â¶](#zipimport.zipimporter.load_module "Link to this definition")
    :   Load the module specified by *fullname*. *fullname* must be the fully
        qualified (dotted) module name. Returns the imported module on success,
        raises [`ZipImportError`](#zipimport.ZipImportError "zipimport.ZipImportError") on failure.

        Deprecated since version 3.10, will be removed in version 3.15: Use [`exec_module()`](#zipimport.zipimporter.exec_module "zipimport.zipimporter.exec_module") instead.

    invalidate\_caches()[Â¶](#zipimport.zipimporter.invalidate_caches "Link to this definition")
    :   Clear out the internal cache of information about files found within
        the ZIP archive.

        Added in version 3.10.

    archive[Â¶](#zipimport.zipimporter.archive "Link to this definition")
    :   The file name of the importerâs associated ZIP file, without a possible
        subpath.

    prefix[Â¶](#zipimport.zipimporter.prefix "Link to this definition")
    :   The subpath within the ZIP file where modules are searched. This is the
        empty string for zipimporter objects which point to the root of the ZIP
        file.

    The [`archive`](#zipimport.zipimporter.archive "zipimport.zipimporter.archive") and [`prefix`](#zipimport.zipimporter.prefix "zipimport.zipimporter.prefix") attributes, when combined with a
    slash, equal the original *archivepath* argument given to the
    `zipimporter` constructor.

## Examples[Â¶](#examples "Link to this heading")

Here is an example that imports a module from a ZIP archive - note that the
`zipimport` module is not explicitly used.

```
$ unzip -l example_archive.zip
Archive:  example_archive.zip
  Length     Date   Time    Name
 --------    ----   ----    ----
     8467  01-01-00 12:30   example.py
 --------                   -------
     8467                   1 file
```

```
>>> import sys
>>> # Add the archive to the front of the module search path
>>> sys.path.insert(0, 'example_archive.zip')
>>> import example
>>> example.__file__
'example_archive.zip/example.py'
```
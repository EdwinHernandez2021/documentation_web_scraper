# `pyclbr` â Python module browser support[Â¶](#module-pyclbr "Link to this heading")

**Source code:** [Lib/pyclbr.py](https://github.com/python/cpython/tree/3.14/Lib/pyclbr.py)

---

The `pyclbr` module provides limited information about the
functions, classes, and methods defined in a Python-coded module. The
information is sufficient to implement a module browser. The
information is extracted from the Python source code rather than by
importing the module, so this module is safe to use with untrusted code.
This restriction makes it impossible to use this module with modules not
implemented in Python, including all standard and optional extension
modules.

pyclbr.readmodule(*module*, *path=None*)[Â¶](#pyclbr.readmodule "Link to this definition")
:   Return a dictionary mapping module-level class names to class
    descriptors. If possible, descriptors for imported base classes are
    included. Parameter *module* is a string with the name of the module
    to read; it may be the name of a module within a package. If given,
    *path* is a sequence of directory paths prepended to `sys.path`,
    which is used to locate the module source code.

    This function is the original interface and is only kept for back
    compatibility. It returns a filtered version of the following.

pyclbr.readmodule\_ex(*module*, *path=None*)[Â¶](#pyclbr.readmodule_ex "Link to this definition")
:   Return a dictionary-based tree containing a function or class
    descriptors for each function and class defined in the module with a
    `def` or `class` statement. The returned dictionary maps
    module-level function and class names to their descriptors. Nested
    objects are entered into the children dictionary of their parent. As
    with readmodule, *module* names the module to be read and *path* is
    prepended to sys.path. If the module being read is a package, the
    returned dictionary has a key `'__path__'` whose value is a list
    containing the package search path.

Added in version 3.7: Descriptors for nested definitions. They are accessed through the
new children attribute. Each has a new parent attribute.

The descriptors returned by these functions are instances of
Function and Class classes. Users are not expected to create instances
of these classes.

## Function Objects[Â¶](#function-objects "Link to this heading")

*class* pyclbr.Function[Â¶](#pyclbr.Function "Link to this definition")
:   Class `Function` instances describe functions defined by def
    statements. They have the following attributes:

    file[Â¶](#pyclbr.Function.file "Link to this definition")
    :   Name of the file in which the function is defined.

    module[Â¶](#pyclbr.Function.module "Link to this definition")
    :   The name of the module defining the function described.

    name[Â¶](#pyclbr.Function.name "Link to this definition")
    :   The name of the function.

    lineno[Â¶](#pyclbr.Function.lineno "Link to this definition")
    :   The line number in the file where the definition starts.

    parent[Â¶](#pyclbr.Function.parent "Link to this definition")
    :   For top-level functions, `None`. For nested functions, the parent.

        Added in version 3.7.

    children[Â¶](#pyclbr.Function.children "Link to this definition")
    :   A [`dictionary`](stdtypes.html#dict "dict") mapping names to descriptors for nested functions and
        classes.

        Added in version 3.7.

    is\_async[Â¶](#pyclbr.Function.is_async "Link to this definition")
    :   `True` for functions that are defined with the
        [`async`](../reference/compound_stmts.html#async-def) prefix, `False` otherwise.

        Added in version 3.10.

## Class Objects[Â¶](#class-objects "Link to this heading")

*class* pyclbr.Class[Â¶](#pyclbr.Class "Link to this definition")
:   Class `Class` instances describe classes defined by class
    statements. They have the same attributes as [`Functions`](#pyclbr.Function "pyclbr.Function")
    and two more.

    file[Â¶](#pyclbr.Class.file "Link to this definition")
    :   Name of the file in which the class is defined.

    module[Â¶](#pyclbr.Class.module "Link to this definition")
    :   The name of the module defining the class described.

    name[Â¶](#pyclbr.Class.name "Link to this definition")
    :   The name of the class.

    lineno[Â¶](#pyclbr.Class.lineno "Link to this definition")
    :   The line number in the file where the definition starts.

    parent[Â¶](#pyclbr.Class.parent "Link to this definition")
    :   For top-level classes, `None`. For nested classes, the parent.

        Added in version 3.7.

    children[Â¶](#pyclbr.Class.children "Link to this definition")
    :   A dictionary mapping names to descriptors for nested functions and
        classes.

        Added in version 3.7.

    super[Â¶](#pyclbr.Class.super "Link to this definition")
    :   A list of `Class` objects which describe the immediate base
        classes of the class being described. Classes which are named as
        superclasses but which are not discoverable by [`readmodule_ex()`](#pyclbr.readmodule_ex "pyclbr.readmodule_ex")
        are listed as a string with the class name instead of as
        `Class` objects.

    methods[Â¶](#pyclbr.Class.methods "Link to this definition")
    :   A [`dictionary`](stdtypes.html#dict "dict") mapping method names to line numbers.
        This can be derived from the newer [`children`](#pyclbr.Class.children "pyclbr.Class.children") dictionary,
        but remains for
        back-compatibility.
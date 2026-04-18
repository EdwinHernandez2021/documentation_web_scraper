# `inspect` â Inspect live objects[Â¶](#inspect-inspect-live-objects "Link to this heading")

**Source code:** [Lib/inspect.py](https://github.com/python/cpython/tree/3.14/Lib/inspect.py)

---

The `inspect` module provides several useful functions to help get
information about live objects such as modules, classes, methods, functions,
tracebacks, frame objects, and code objects. For example, it can help you
examine the contents of a class, retrieve the source code of a method, extract
and format the argument list for a function, or get all the information you need
to display a detailed traceback.

There are four main kinds of services provided by this module: type checking,
getting source code, inspecting classes and functions, and examining the
interpreter stack.

## Types and members[Â¶](#types-and-members "Link to this heading")

The [`getmembers()`](#inspect.getmembers "inspect.getmembers") function retrieves the members of an object such as a
class or module. The functions whose names begin with âisâ are mainly
provided as convenient choices for the second argument to `getmembers()`.
They also help you determine when you can expect to find the following special
attributes (see [Import-related attributes on module objects](../reference/datamodel.html#import-mod-attrs) for module attributes):

| Type | Attribute | Description |
| --- | --- | --- |
| class | \_\_doc\_\_ | documentation string |
|  | \_\_name\_\_ | name with which this class was defined |
|  | \_\_qualname\_\_ | qualified name |
|  | \_\_module\_\_ | name of module in which this class was defined |
|  | \_\_type\_params\_\_ | A tuple containing the [type parameters](../reference/compound_stmts.html#type-params) of a generic class |
| method | \_\_doc\_\_ | documentation string |
|  | \_\_name\_\_ | name with which this method was defined |
|  | \_\_qualname\_\_ | qualified name |
|  | \_\_func\_\_ | function object containing implementation of method |
|  | \_\_self\_\_ | instance to which this method is bound, or `None` |
|  | \_\_module\_\_ | name of module in which this method was defined |
| function | \_\_doc\_\_ | documentation string |
|  | \_\_name\_\_ | name with which this function was defined |
|  | \_\_qualname\_\_ | qualified name |
|  | \_\_code\_\_ | code object containing compiled function [bytecode](../glossary.html#term-bytecode) |
|  | \_\_defaults\_\_ | tuple of any default values for positional or keyword parameters |
|  | \_\_kwdefaults\_\_ | mapping of any default values for keyword-only parameters |
|  | \_\_globals\_\_ | global namespace in which this function was defined |
|  | \_\_builtins\_\_ | builtins namespace |
|  | \_\_annotations\_\_ | mapping of parameters names to annotations; `"return"` key is reserved for return annotations. |
|  | \_\_type\_params\_\_ | A tuple containing the [type parameters](../reference/compound_stmts.html#type-params) of a generic function |
|  | \_\_module\_\_ | name of module in which this function was defined |
| traceback | tb\_frame | frame object at this level |
|  | tb\_lasti | index of last attempted instruction in bytecode |
|  | tb\_lineno | current line number in Python source code |
|  | tb\_next | next inner traceback object (called by this level) |
| frame | f\_back | next outer frame object (this frameâs caller) |
|  | f\_builtins | builtins namespace seen by this frame |
|  | f\_code | code object being executed in this frame |
|  | f\_globals | global namespace seen by this frame |
|  | f\_lasti | index of last attempted instruction in bytecode |
|  | f\_lineno | current line number in Python source code |
|  | f\_locals | local namespace seen by this frame |
|  | f\_generator | returns the generator or coroutine object that owns this frame, or `None` if the frame is of a regular function |
|  | f\_trace | tracing function for this frame, or `None` |
|  | f\_trace\_lines | indicate whether a tracing event is triggered for each source source line |
|  | f\_trace\_opcodes | indicate whether per-opcode events are requested |
|  | clear() | used to clear all references to local variables |
| code | co\_argcount | number of arguments (not including keyword only arguments, \* or \*\* args) |
|  | co\_code | string of raw compiled bytecode |
|  | co\_cellvars | tuple of names of cell variables (referenced by containing scopes) |
|  | co\_consts | tuple of constants used in the bytecode |
|  | co\_filename | name of file in which this code object was created |
|  | co\_firstlineno | number of first line in Python source code |
|  | co\_flags | bitmap of `CO_*` flags, read more [here](#inspect-module-co-flags) |
|  | co\_lnotab | encoded mapping of line numbers to bytecode indices |
|  | co\_freevars | tuple of names of free variables (referenced via a functionâs closure) |
|  | co\_posonlyargcount | number of positional only arguments |
|  | co\_kwonlyargcount | number of keyword only arguments (not including \*\* arg) |
|  | co\_name | name with which this code object was defined |
|  | co\_qualname | fully qualified name with which this code object was defined |
|  | co\_names | tuple of names other than arguments and function locals |
|  | co\_nlocals | number of local variables |
|  | co\_stacksize | virtual machine stack space required |
|  | co\_varnames | tuple of names of arguments and local variables |
|  | co\_lines() | returns an iterator that yields successive bytecode ranges |
|  | co\_positions() | returns an iterator of source code positions for each bytecode instruction |
|  | replace() | returns a copy of the code object with new values |
| generator | \_\_name\_\_ | name |
|  | \_\_qualname\_\_ | qualified name |
|  | gi\_frame | frame |
|  | gi\_running | is the generator running? |
|  | gi\_suspended | is the generator suspended? |
|  | gi\_code | code |
|  | gi\_yieldfrom | object being iterated by `yield from`, or `None` |
| async generator | \_\_name\_\_ | name |
|  | \_\_qualname\_\_ | qualified name |
|  | ag\_await | object being awaited on, or `None` |
|  | ag\_frame | frame |
|  | ag\_running | is the generator running? |
|  | ag\_suspended | is the generator suspended? |
|  | ag\_code | code |
| coroutine | \_\_name\_\_ | name |
|  | \_\_qualname\_\_ | qualified name |
|  | cr\_await | object being awaited on, or `None` |
|  | cr\_frame | frame |
|  | cr\_running | is the coroutine running? |
|  | cr\_suspended | is the coroutine suspended? |
|  | cr\_code | code |
|  | cr\_origin | where coroutine was created, or `None`. See [`sys.set_coroutine_origin_tracking_depth()`](sys.html#sys.set_coroutine_origin_tracking_depth "sys.set_coroutine_origin_tracking_depth") |
| builtin | \_\_doc\_\_ | documentation string |
|  | \_\_name\_\_ | original name of this function or method |
|  | \_\_qualname\_\_ | qualified name |
|  | \_\_self\_\_ | instance to which a method is bound, or `None` |

Changed in version 3.5: Add `__qualname__` and `gi_yieldfrom` attributes to generators.

The `__name__` attribute of generators is now set from the function
name, instead of the code name, and it can now be modified.

Changed in version 3.7: Add `cr_origin` attribute to coroutines.

Changed in version 3.10: Add `__builtins__` attribute to functions.

Changed in version 3.11: Add `gi_suspended` attribute to generators.

Changed in version 3.11: Add `cr_suspended` attribute to coroutines.

Changed in version 3.12: Add `ag_suspended` attribute to async generators.

Changed in version 3.14: Add `f_generator` attribute to frames.

inspect.getmembers(*object*[, *predicate*])[Â¶](#inspect.getmembers "Link to this definition")
:   Return all the members of an object in a list of `(name, value)`
    pairs sorted by name. If the optional *predicate* argumentâwhich will be
    called with the `value` object of each memberâis supplied, only members
    for which the predicate returns a true value are included.

    Note

    `getmembers()` will only return class attributes defined in the
    metaclass when the argument is a class and those attributes have been
    listed in the metaclassâ custom [`__dir__()`](../reference/datamodel.html#object.__dir__ "object.__dir__").

inspect.getmembers\_static(*object*[, *predicate*])[Â¶](#inspect.getmembers_static "Link to this definition")
:   Return all the members of an object in a list of `(name, value)`
    pairs sorted by name without triggering dynamic lookup via the descriptor
    protocol, \_\_getattr\_\_ or \_\_getattribute\_\_. Optionally, only return members
    that satisfy a given predicate.

    Note

    `getmembers_static()` may not be able to retrieve all members
    that getmembers can fetch (like dynamically created attributes)
    and may find members that getmembers canât (like descriptors
    that raise AttributeError). It can also return descriptor objects
    instead of instance members in some cases.

    Added in version 3.11.

inspect.getmodulename(*path*)[Â¶](#inspect.getmodulename "Link to this definition")
:   Return the name of the module named by the file *path*, without including the
    names of enclosing packages. The file extension is checked against all of
    the entries in [`importlib.machinery.all_suffixes()`](importlib.html#importlib.machinery.all_suffixes "importlib.machinery.all_suffixes"). If it matches,
    the final path component is returned with the extension removed.
    Otherwise, `None` is returned.

    Note that this function *only* returns a meaningful name for actual
    Python modules - paths that potentially refer to Python packages will
    still return `None`.

    Changed in version 3.3: The function is based directly on [`importlib`](importlib.html#module-importlib "importlib: The implementation of the import machinery.").

inspect.ismodule(*object*)[Â¶](#inspect.ismodule "Link to this definition")
:   Return `True` if the object is a module.

inspect.isclass(*object*)[Â¶](#inspect.isclass "Link to this definition")
:   Return `True` if the object is a class, whether built-in or created in Python
    code.

inspect.ismethod(*object*)[Â¶](#inspect.ismethod "Link to this definition")
:   Return `True` if the object is a bound method written in Python.

inspect.ispackage(*object*)[Â¶](#inspect.ispackage "Link to this definition")
:   Return `True` if the object is a [package](../glossary.html#term-package).

    Added in version 3.14.

inspect.isfunction(*object*)[Â¶](#inspect.isfunction "Link to this definition")
:   Return `True` if the object is a Python function, which includes functions
    created by a [lambda](../glossary.html#term-lambda) expression.

inspect.isgeneratorfunction(*object*)[Â¶](#inspect.isgeneratorfunction "Link to this definition")
:   Return `True` if the object is a Python generator function.

    Changed in version 3.8: Functions wrapped in [`functools.partial()`](functools.html#functools.partial "functools.partial") now return `True` if the
    wrapped function is a Python generator function.

    Changed in version 3.13: Functions wrapped in [`functools.partialmethod()`](functools.html#functools.partialmethod "functools.partialmethod") now return `True`
    if the wrapped function is a Python generator function.

inspect.isgenerator(*object*)[Â¶](#inspect.isgenerator "Link to this definition")
:   Return `True` if the object is a generator.

inspect.iscoroutinefunction(*object*)[Â¶](#inspect.iscoroutinefunction "Link to this definition")
:   Return `True` if the object is a [coroutine function](../glossary.html#term-coroutine-function) (a function
    defined with an [`async def`](../reference/compound_stmts.html#async-def) syntax), a [`functools.partial()`](functools.html#functools.partial "functools.partial")
    wrapping a coroutine function, or a sync function marked with
    [`markcoroutinefunction()`](#inspect.markcoroutinefunction "inspect.markcoroutinefunction").

    Added in version 3.5.

    Changed in version 3.8: Functions wrapped in [`functools.partial()`](functools.html#functools.partial "functools.partial") now return `True` if the
    wrapped function is a [coroutine function](../glossary.html#term-coroutine-function).

    Changed in version 3.12: Sync functions marked with [`markcoroutinefunction()`](#inspect.markcoroutinefunction "inspect.markcoroutinefunction") now return
    `True`.

    Changed in version 3.13: Functions wrapped in [`functools.partialmethod()`](functools.html#functools.partialmethod "functools.partialmethod") now return `True`
    if the wrapped function is a [coroutine function](../glossary.html#term-coroutine-function).

inspect.markcoroutinefunction(*func*)[Â¶](#inspect.markcoroutinefunction "Link to this definition")
:   Decorator to mark a callable as a [coroutine function](../glossary.html#term-coroutine-function) if it would not
    otherwise be detected by [`iscoroutinefunction()`](#inspect.iscoroutinefunction "inspect.iscoroutinefunction").

    This may be of use for sync functions that return a [coroutine](../glossary.html#term-coroutine), if
    the function is passed to an API that requires [`iscoroutinefunction()`](#inspect.iscoroutinefunction "inspect.iscoroutinefunction").

    When possible, using an [`async def`](../reference/compound_stmts.html#async-def) function is preferred. Also
    acceptable is calling the function and testing the return with
    [`iscoroutine()`](#inspect.iscoroutine "inspect.iscoroutine").

    Added in version 3.12.

inspect.iscoroutine(*object*)[Â¶](#inspect.iscoroutine "Link to this definition")
:   Return `True` if the object is a [coroutine](../glossary.html#term-coroutine) created by an
    [`async def`](../reference/compound_stmts.html#async-def) function.

    Added in version 3.5.

inspect.isawaitable(*object*)[Â¶](#inspect.isawaitable "Link to this definition")
:   Return `True` if the object can be used in [`await`](../reference/expressions.html#await) expression.

    Can also be used to distinguish generator-based coroutines from regular
    generators:

    ```
    import types

    def gen():
        yield
    @types.coroutine
    def gen_coro():
        yield

    assert not isawaitable(gen())
    assert isawaitable(gen_coro())
    ```

    Added in version 3.5.

inspect.isasyncgenfunction(*object*)[Â¶](#inspect.isasyncgenfunction "Link to this definition")
:   Return `True` if the object is an [asynchronous generator](../glossary.html#term-asynchronous-generator) function,
    for example:

    ```
    >>> async def agen():
    ...     yield 1
    ...
    >>> inspect.isasyncgenfunction(agen)
    True
    ```

    Added in version 3.6.

    Changed in version 3.8: Functions wrapped in [`functools.partial()`](functools.html#functools.partial "functools.partial") now return `True` if the
    wrapped function is an [asynchronous generator](../glossary.html#term-asynchronous-generator) function.

    Changed in version 3.13: Functions wrapped in [`functools.partialmethod()`](functools.html#functools.partialmethod "functools.partialmethod") now return `True`
    if the wrapped function is a [asynchronous generator](../glossary.html#term-asynchronous-generator) function.

inspect.isasyncgen(*object*)[Â¶](#inspect.isasyncgen "Link to this definition")
:   Return `True` if the object is an [asynchronous generator iterator](../glossary.html#term-asynchronous-generator-iterator)
    created by an [asynchronous generator](../glossary.html#term-asynchronous-generator) function.

    Added in version 3.6.

inspect.istraceback(*object*)[Â¶](#inspect.istraceback "Link to this definition")
:   Return `True` if the object is a traceback.

inspect.isframe(*object*)[Â¶](#inspect.isframe "Link to this definition")
:   Return `True` if the object is a frame.

inspect.iscode(*object*)[Â¶](#inspect.iscode "Link to this definition")
:   Return `True` if the object is a code.

inspect.isbuiltin(*object*)[Â¶](#inspect.isbuiltin "Link to this definition")
:   Return `True` if the object is a built-in function or a bound built-in method.

inspect.ismethodwrapper(*object*)[Â¶](#inspect.ismethodwrapper "Link to this definition")
:   Return `True` if the type of object is a [`MethodWrapperType`](types.html#types.MethodWrapperType "types.MethodWrapperType").

    These are instances of [`MethodWrapperType`](types.html#types.MethodWrapperType "types.MethodWrapperType"), such as [`__str__()`](../reference/datamodel.html#object.__str__ "object.__str__"),
    [`__eq__()`](../reference/datamodel.html#object.__eq__ "object.__eq__") and [`__repr__()`](../reference/datamodel.html#object.__repr__ "object.__repr__").

    Added in version 3.11.

inspect.isroutine(*object*)[Â¶](#inspect.isroutine "Link to this definition")
:   Return `True` if the object is a user-defined or built-in function or method.

inspect.isabstract(*object*)[Â¶](#inspect.isabstract "Link to this definition")
:   Return `True` if the object is an abstract base class.

inspect.ismethoddescriptor(*object*)[Â¶](#inspect.ismethoddescriptor "Link to this definition")
:   Return `True` if the object is a method descriptor, but not if
    [`ismethod()`](#inspect.ismethod "inspect.ismethod"), [`isclass()`](#inspect.isclass "inspect.isclass"), [`isfunction()`](#inspect.isfunction "inspect.isfunction") or [`isbuiltin()`](#inspect.isbuiltin "inspect.isbuiltin")
    are true.

    This, for example, is true of `int.__add__`. An object passing this test
    has a [`__get__()`](../reference/datamodel.html#object.__get__ "object.__get__") method, but not a [`__set__()`](../reference/datamodel.html#object.__set__ "object.__set__")
    method or a [`__delete__()`](../reference/datamodel.html#object.__delete__ "object.__delete__") method. Beyond that, the set of
    attributes varies. A [`__name__`](stdtypes.html#definition.__name__ "definition.__name__") attribute is usually
    sensible, and [`__doc__`](stdtypes.html#definition.__doc__ "definition.__doc__") often is.

    Methods implemented via descriptors that also pass one of the other tests
    return `False` from the `ismethoddescriptor()` test, simply because the
    other tests promise more â you can, e.g., count on having the
    [`__func__`](../reference/datamodel.html#method.__func__ "method.__func__") attribute (etc) when an object passes
    [`ismethod()`](#inspect.ismethod "inspect.ismethod").

    Changed in version 3.13: This function no longer incorrectly reports objects with [`__get__()`](../reference/datamodel.html#object.__get__ "object.__get__")
    and [`__delete__()`](../reference/datamodel.html#object.__delete__ "object.__delete__"), but not [`__set__()`](../reference/datamodel.html#object.__set__ "object.__set__"), as being method
    descriptors (such objects are data descriptors, not method descriptors).

inspect.isdatadescriptor(*object*)[Â¶](#inspect.isdatadescriptor "Link to this definition")
:   Return `True` if the object is a data descriptor.

    Data descriptors have a [`__set__`](../reference/datamodel.html#object.__set__ "object.__set__") or a [`__delete__`](../reference/datamodel.html#object.__delete__ "object.__delete__") method.
    Examples are properties (defined in Python), getsets, and members. The
    latter two are defined in C and there are more specific tests available for
    those types, which is robust across Python implementations. Typically, data
    descriptors will also have [`__name__`](stdtypes.html#definition.__name__ "definition.__name__") and `__doc__` attributes
    (properties, getsets, and members have both of these attributes), but this is
    not guaranteed.

inspect.isgetsetdescriptor(*object*)[Â¶](#inspect.isgetsetdescriptor "Link to this definition")
:   Return `True` if the object is a getset descriptor.

    **CPython implementation detail:** getsets are attributes defined in extension modules via
    [`PyGetSetDef`](../c-api/structures.html#c.PyGetSetDef "PyGetSetDef") structures. For Python implementations without such
    types, this method will always return `False`.

inspect.ismemberdescriptor(*object*)[Â¶](#inspect.ismemberdescriptor "Link to this definition")
:   Return `True` if the object is a member descriptor.

    **CPython implementation detail:** Member descriptors are attributes defined in extension modules via
    [`PyMemberDef`](../c-api/structures.html#c.PyMemberDef "PyMemberDef") structures. For Python implementations without such
    types, this method will always return `False`.

## Retrieving source code[Â¶](#retrieving-source-code "Link to this heading")

inspect.getdoc(*object*)[Â¶](#inspect.getdoc "Link to this definition")
:   Get the documentation string for an object, cleaned up with [`cleandoc()`](#inspect.cleandoc "inspect.cleandoc").
    If the documentation string for an object is not provided and the object is
    a class, a method, a property or a descriptor, retrieve the documentation
    string from the inheritance hierarchy.
    Return `None` if the documentation string is invalid or missing.

    Changed in version 3.5: Documentation strings are now inherited if not overridden.

inspect.getcomments(*object*)[Â¶](#inspect.getcomments "Link to this definition")
:   Return in a single string any lines of comments immediately preceding the
    objectâs source code (for a class, function, or method), or at the top of the
    Python source file (if the object is a module). If the objectâs source code
    is unavailable, return `None`. This could happen if the object has been
    defined in C or the interactive shell.

inspect.getfile(*object*)[Â¶](#inspect.getfile "Link to this definition")
:   Return the name of the (text or binary) file in which an object was defined.
    This will fail with a [`TypeError`](exceptions.html#TypeError "TypeError") if the object is a built-in module,
    class, or function.

inspect.getmodule(*object*)[Â¶](#inspect.getmodule "Link to this definition")
:   Try to guess which module an object was defined in. Return `None`
    if the module cannot be determined.

inspect.getsourcefile(*object*)[Â¶](#inspect.getsourcefile "Link to this definition")
:   Return the name of the Python source file in which an object was defined
    or `None` if no way can be identified to get the source. This
    will fail with a [`TypeError`](exceptions.html#TypeError "TypeError") if the object is a built-in module, class, or
    function.

inspect.getsourcelines(*object*)[Â¶](#inspect.getsourcelines "Link to this definition")
:   Return a list of source lines and starting line number for an object. The
    argument may be a module, class, method, function, traceback, frame, or code
    object. The source code is returned as a list of the lines corresponding to the
    object and the line number indicates where in the original source file the first
    line of code was found. An [`OSError`](exceptions.html#OSError "OSError") is raised if the source code cannot
    be retrieved.
    A [`TypeError`](exceptions.html#TypeError "TypeError") is raised if the object is a built-in module, class, or
    function.

    Changed in version 3.3: [`OSError`](exceptions.html#OSError "OSError") is raised instead of [`IOError`](exceptions.html#IOError "IOError"), now an alias of the
    former.

inspect.getsource(*object*)[Â¶](#inspect.getsource "Link to this definition")
:   Return the text of the source code for an object. The argument may be a module,
    class, method, function, traceback, frame, or code object. The source code is
    returned as a single string. An [`OSError`](exceptions.html#OSError "OSError") is raised if the source code
    cannot be retrieved.
    A [`TypeError`](exceptions.html#TypeError "TypeError") is raised if the object is a built-in module, class, or
    function.

    Changed in version 3.3: [`OSError`](exceptions.html#OSError "OSError") is raised instead of [`IOError`](exceptions.html#IOError "IOError"), now an alias of the
    former.

inspect.cleandoc(*doc*)[Â¶](#inspect.cleandoc "Link to this definition")
:   Clean up indentation from docstrings that are indented to line up with blocks
    of code.

    All leading whitespace is removed from the first line. Any leading whitespace
    that can be uniformly removed from the second line onwards is removed. Empty
    lines at the beginning and end are subsequently removed. Also, all tabs are
    expanded to spaces.

## Introspecting callables with the Signature object[Â¶](#introspecting-callables-with-the-signature-object "Link to this heading")

Added in version 3.3.

The [`Signature`](#inspect.Signature "inspect.Signature") object represents the call signature of a callable object
and its return annotation. To retrieve a `Signature` object,
use the `signature()`
function.

inspect.signature(*callable*, *\**, *follow\_wrapped=True*, *globals=None*, *locals=None*, *eval\_str=False*, *annotation\_format=Format.VALUE*)[Â¶](#inspect.signature "Link to this definition")
:   Return a [`Signature`](#inspect.Signature "inspect.Signature") object for the given *callable*:

    ```
    >>> from inspect import signature
    >>> def foo(a, *, b:int, **kwargs):
    ...     pass

    >>> sig = signature(foo)

    >>> str(sig)
    '(a, *, b: int, **kwargs)'

    >>> str(sig.parameters['b'])
    'b: int'

    >>> sig.parameters['b'].annotation
    <class 'int'>
    ```

    Accepts a wide range of Python callables, from plain functions and classes to
    [`functools.partial()`](functools.html#functools.partial "functools.partial") objects.

    If some of the annotations are strings (e.g., because
    `from __future__ import annotations` was used), `signature()` will
    attempt to automatically un-stringize the annotations using
    [`annotationlib.get_annotations()`](annotationlib.html#annotationlib.get_annotations "annotationlib.get_annotations"). The
    *globals*, *locals*, and *eval\_str* parameters are passed
    into `annotationlib.get_annotations()` when resolving the
    annotations; see the documentation for `annotationlib.get_annotations()`
    for instructions on how to use these parameters. A member of the
    [`annotationlib.Format`](annotationlib.html#annotationlib.Format "annotationlib.Format") enum can be passed to the
    *annotation\_format* parameter to control the format of the returned
    annotations. For example, use
    `annotation_format=annotationlib.Format.STRING` to return annotations in string
    format.

    Raises [`ValueError`](exceptions.html#ValueError "ValueError") if no signature can be provided, and
    [`TypeError`](exceptions.html#TypeError "TypeError") if that type of object is not supported. Also,
    if the annotations are stringized, and *eval\_str* is not false,
    the `eval()` call(s) to un-stringize the annotations in [`annotationlib.get_annotations()`](annotationlib.html#annotationlib.get_annotations "annotationlib.get_annotations")
    could potentially raise any kind of exception.

    A slash (/) in the signature of a function denotes that the parameters prior
    to it are positional-only. For more info, see
    [the FAQ entry on positional-only parameters](../faq/programming.html#faq-positional-only-arguments).

    Changed in version 3.5: The *follow\_wrapped* parameter was added.
    Pass `False` to get a signature of
    *callable* specifically (`callable.__wrapped__` will not be used to
    unwrap decorated callables.)

    Changed in version 3.10: The *globals*, *locals*, and *eval\_str* parameters were added.

    Changed in version 3.14: The *annotation\_format* parameter was added.

    Note

    Some callables may not be introspectable in certain implementations of
    Python. For example, in CPython, some built-in functions defined in
    C provide no metadata about their arguments.

    **CPython implementation detail:** If the passed object has a `__signature__` attribute,
    we may use it to create the signature.
    The exact semantics are an implementation detail and are subject to
    unannounced changes. Consult the source code for current semantics.

*class* inspect.Signature(*parameters=None*, *\**, *return\_annotation=Signature.empty*)[Â¶](#inspect.Signature "Link to this definition")
:   A `Signature` object represents the call signature of a function
    and its return
    annotation. For each parameter accepted by the function it stores a
    [`Parameter`](#inspect.Parameter "inspect.Parameter") object in its [`parameters`](#inspect.Signature.parameters "inspect.Signature.parameters") collection.

    The optional *parameters* argument is a sequence of [`Parameter`](#inspect.Parameter "inspect.Parameter")
    objects, which is validated to check that there are no parameters with
    duplicate names, and that the parameters are in the right order, i.e.
    positional-only first, then positional-or-keyword, and that parameters with
    defaults follow parameters without defaults.

    The optional *return\_annotation* argument can be an arbitrary Python object.
    It represents the âreturnâ annotation of the callable.

    `Signature` objects are *immutable*. Use [`Signature.replace()`](#inspect.Signature.replace "inspect.Signature.replace") or
    [`copy.replace()`](copy.html#copy.replace "copy.replace") to make a modified copy.

    Changed in version 3.5: `Signature` objects are now picklable and [hashable](../glossary.html#term-hashable).

    empty[Â¶](#inspect.Signature.empty "Link to this definition")
    :   A special class-level marker to specify absence of a return annotation.

    parameters[Â¶](#inspect.Signature.parameters "Link to this definition")
    :   An ordered mapping of parametersâ names to the corresponding
        [`Parameter`](#inspect.Parameter "inspect.Parameter") objects. Parameters appear in strict definition
        order, including keyword-only parameters.

        Changed in version 3.7: Python only explicitly guaranteed that it preserved the declaration
        order of keyword-only parameters as of version 3.7, although in practice
        this order had always been preserved in Python 3.

    return\_annotation[Â¶](#inspect.Signature.return_annotation "Link to this definition")
    :   The âreturnâ annotation for the callable. If the callable has no âreturnâ
        annotation, this attribute is set to [`Signature.empty`](#inspect.Signature.empty "inspect.Signature.empty").

    bind(*\*args*, *\*\*kwargs*)[Â¶](#inspect.Signature.bind "Link to this definition")
    :   Create a mapping from positional and keyword arguments to parameters.
        Returns [`BoundArguments`](#inspect.BoundArguments "inspect.BoundArguments") if `*args` and `**kwargs` match the
        signature, or raises a [`TypeError`](exceptions.html#TypeError "TypeError").

    bind\_partial(*\*args*, *\*\*kwargs*)[Â¶](#inspect.Signature.bind_partial "Link to this definition")
    :   Works the same way as [`Signature.bind()`](#inspect.Signature.bind "inspect.Signature.bind"), but allows the omission of
        some required arguments (mimics [`functools.partial()`](functools.html#functools.partial "functools.partial") behavior.)
        Returns [`BoundArguments`](#inspect.BoundArguments "inspect.BoundArguments"), or raises a [`TypeError`](exceptions.html#TypeError "TypeError") if the
        passed arguments do not match the signature.

    replace(*\*[, parameters][, return\_annotation]*)[Â¶](#inspect.Signature.replace "Link to this definition")
    :   Create a new `Signature` instance based on the instance
        `replace()` was invoked on.
        It is possible to pass different *parameters* and/or
        *return\_annotation* to override the corresponding properties of the base
        signature. To remove `return_annotation` from the copied
        `Signature`, pass in
        [`Signature.empty`](#inspect.Signature.empty "inspect.Signature.empty").

        ```
        >>> def test(a, b):
        ...     pass
        ...
        >>> sig = signature(test)
        >>> new_sig = sig.replace(return_annotation="new return anno")
        >>> str(new_sig)
        "(a, b) -> 'new return anno'"
        ```

        `Signature` objects are also supported by the generic function
        [`copy.replace()`](copy.html#copy.replace "copy.replace").

    format(*\**, *max\_width=None*, *quote\_annotation\_strings=True*)[Â¶](#inspect.Signature.format "Link to this definition")
    :   Create a string representation of the `Signature` object.

        If *max\_width* is passed, the method will attempt to fit
        the signature into lines of at most *max\_width* characters.
        If the signature is longer than *max\_width*,
        all parameters will be on separate lines.

        If *quote\_annotation\_strings* is False, [annotations](../glossary.html#term-annotation)
        in the signature are displayed without opening and closing quotation
        marks if they are strings. This is useful if the signature was created with the
        [`STRING`](annotationlib.html#annotationlib.Format.STRING "annotationlib.Format.STRING") format or if
        `from __future__ import annotations` was used.

        Added in version 3.13.

        Changed in version 3.14: The *unquote\_annotations* parameter was added.

    *classmethod* from\_callable(*obj*, *\**, *follow\_wrapped=True*, *globals=None*, *locals=None*, *eval\_str=False*)[Â¶](#inspect.Signature.from_callable "Link to this definition")
    :   Return a `Signature` (or its subclass) object for a given callable
        *obj*.

        This method simplifies subclassing of `Signature`:

        ```
        class MySignature(Signature):
            pass
        sig = MySignature.from_callable(sum)
        assert isinstance(sig, MySignature)
        ```

        Its behavior is otherwise identical to that of [`signature()`](#inspect.signature "inspect.signature").

        Added in version 3.5.

        Changed in version 3.10: The *globals*, *locals*, and *eval\_str* parameters were added.

*class* inspect.Parameter(*name*, *kind*, *\**, *default=Parameter.empty*, *annotation=Parameter.empty*)[Â¶](#inspect.Parameter "Link to this definition")
:   `Parameter` objects are *immutable*.
    Instead of modifying a `Parameter` object,
    you can use [`Parameter.replace()`](#inspect.Parameter.replace "inspect.Parameter.replace") or [`copy.replace()`](copy.html#copy.replace "copy.replace") to create a modified copy.

    Changed in version 3.5: Parameter objects are now picklable and [hashable](../glossary.html#term-hashable).

    empty[Â¶](#inspect.Parameter.empty "Link to this definition")
    :   A special class-level marker to specify absence of default values and
        annotations.

    name[Â¶](#inspect.Parameter.name "Link to this definition")
    :   The name of the parameter as a string. The name must be a valid
        Python identifier.

        **CPython implementation detail:** CPython generates implicit parameter names of the form `.0` on the
        code objects used to implement comprehensions and generator
        expressions.

        Changed in version 3.6: These parameter names are now exposed by this module as names like
        `implicit0`.

    default[Â¶](#inspect.Parameter.default "Link to this definition")
    :   The default value for the parameter. If the parameter has no default
        value, this attribute is set to [`Parameter.empty`](#inspect.Parameter.empty "inspect.Parameter.empty").

    annotation[Â¶](#inspect.Parameter.annotation "Link to this definition")
    :   The annotation for the parameter. If the parameter has no annotation,
        this attribute is set to [`Parameter.empty`](#inspect.Parameter.empty "inspect.Parameter.empty").

    kind[Â¶](#inspect.Parameter.kind "Link to this definition")
    :   Describes how argument values are bound to the parameter. The possible
        values are accessible via `Parameter` (like `Parameter.KEYWORD_ONLY`),
        and support comparison and ordering, in the following order:

        | Name | Meaning |
        | --- | --- |
        | *POSITIONAL\_ONLY* | Value must be supplied as a positional argument. Positional only parameters are those which appear before a `/` entry (if present) in a Python function definition. |
        | *POSITIONAL\_OR\_KEYWORD* | Value may be supplied as either a keyword or positional argument (this is the standard binding behaviour for functions implemented in Python.) |
        | *VAR\_POSITIONAL* | A tuple of positional arguments that arenât bound to any other parameter. This corresponds to a `*args` parameter in a Python function definition. |
        | *KEYWORD\_ONLY* | Value must be supplied as a keyword argument. Keyword only parameters are those which appear after a `*` or `*args` entry in a Python function definition. |
        | *VAR\_KEYWORD* | A dict of keyword arguments that arenât bound to any other parameter. This corresponds to a `**kwargs` parameter in a Python function definition. |

        Example: print all keyword-only arguments without default values:

        ```
        >>> def foo(a, b, *, c, d=10):
        ...     pass

        >>> sig = signature(foo)
        >>> for param in sig.parameters.values():
        ...     if (param.kind == param.KEYWORD_ONLY and
        ...                        param.default is param.empty):
        ...         print('Parameter:', param)
        Parameter: c
        ```

    kind.description[Â¶](#inspect.Parameter.kind.description "Link to this definition")
    :   Describes an enum value of [`Parameter.kind`](#inspect.Parameter.kind "inspect.Parameter.kind").

        Added in version 3.8.

        Example: print all descriptions of arguments:

        ```
        >>> def foo(a, b, *, c, d=10):
        ...     pass

        >>> sig = signature(foo)
        >>> for param in sig.parameters.values():
        ...     print(param.kind.description)
        positional or keyword
        positional or keyword
        keyword-only
        keyword-only
        ```

    replace(*\*[, name][, kind][, default][, annotation]*)[Â¶](#inspect.Parameter.replace "Link to this definition")
    :   Create a new `Parameter` instance based on the instance replaced was invoked
        on. To override a `Parameter` attribute, pass the corresponding
        argument. To remove a default value or/and an annotation from a
        `Parameter`, pass [`Parameter.empty`](#inspect.Parameter.empty "inspect.Parameter.empty").

        ```
        >>> from inspect import Parameter
        >>> param = Parameter('foo', Parameter.KEYWORD_ONLY, default=42)
        >>> str(param)
        'foo=42'

        >>> str(param.replace()) # Will create a shallow copy of 'param'
        'foo=42'

        >>> str(param.replace(default=Parameter.empty, annotation='spam'))
        "foo: 'spam'"
        ```

        `Parameter` objects are also supported by the generic function
        [`copy.replace()`](copy.html#copy.replace "copy.replace").

    Changed in version 3.4: In Python 3.3 `Parameter` objects were allowed to have `name` set
    to `None` if their `kind` was set to `POSITIONAL_ONLY`.
    This is no longer permitted.

*class* inspect.BoundArguments[Â¶](#inspect.BoundArguments "Link to this definition")
:   Result of a [`Signature.bind()`](#inspect.Signature.bind "inspect.Signature.bind") or [`Signature.bind_partial()`](#inspect.Signature.bind_partial "inspect.Signature.bind_partial") call.
    Holds the mapping of arguments to the functionâs parameters.

    arguments[Â¶](#inspect.BoundArguments.arguments "Link to this definition")
    :   A mutable mapping of parametersâ names to argumentsâ values.
        Contains only explicitly bound arguments. Changes in [`arguments`](#inspect.BoundArguments.arguments "inspect.BoundArguments.arguments")
        will reflect in [`args`](#inspect.BoundArguments.args "inspect.BoundArguments.args") and [`kwargs`](#inspect.BoundArguments.kwargs "inspect.BoundArguments.kwargs").

        Should be used in conjunction with [`Signature.parameters`](#inspect.Signature.parameters "inspect.Signature.parameters") for any
        argument processing purposes.

        Note

        Arguments for which [`Signature.bind()`](#inspect.Signature.bind "inspect.Signature.bind") or
        [`Signature.bind_partial()`](#inspect.Signature.bind_partial "inspect.Signature.bind_partial") relied on a default value are skipped.
        However, if needed, use [`BoundArguments.apply_defaults()`](#inspect.BoundArguments.apply_defaults "inspect.BoundArguments.apply_defaults") to add
        them.

        Changed in version 3.9: [`arguments`](#inspect.BoundArguments.arguments "inspect.BoundArguments.arguments") is now of type [`dict`](stdtypes.html#dict "dict"). Formerly, it was of
        type [`collections.OrderedDict`](collections.html#collections.OrderedDict "collections.OrderedDict").

    args[Â¶](#inspect.BoundArguments.args "Link to this definition")
    :   A tuple of positional arguments values. Dynamically computed from the
        [`arguments`](#inspect.BoundArguments.arguments "inspect.BoundArguments.arguments") attribute.

    kwargs[Â¶](#inspect.BoundArguments.kwargs "Link to this definition")
    :   A dict of keyword arguments values. Dynamically computed from the
        [`arguments`](#inspect.BoundArguments.arguments "inspect.BoundArguments.arguments") attribute. Arguments that can be passed positionally
        are included in [`args`](#inspect.BoundArguments.args "inspect.BoundArguments.args") instead.

    signature[Â¶](#inspect.BoundArguments.signature "Link to this definition")
    :   A reference to the parent [`Signature`](#inspect.Signature "inspect.Signature") object.

    apply\_defaults()[Â¶](#inspect.BoundArguments.apply_defaults "Link to this definition")
    :   Set default values for missing arguments.

        For variable-positional arguments (`*args`) the default is an
        empty tuple.

        For variable-keyword arguments (`**kwargs`) the default is an
        empty dict.

        ```
        >>> def foo(a, b='ham', *args): pass
        >>> ba = inspect.signature(foo).bind('spam')
        >>> ba.apply_defaults()
        >>> ba.arguments
        {'a': 'spam', 'b': 'ham', 'args': ()}
        ```

        Added in version 3.5.

    The [`args`](#inspect.BoundArguments.args "inspect.BoundArguments.args") and [`kwargs`](#inspect.BoundArguments.kwargs "inspect.BoundArguments.kwargs") properties can be used to invoke
    functions:

    ```
    def test(a, *, b):
        ...

    sig = signature(test)
    ba = sig.bind(10, b=20)
    test(*ba.args, **ba.kwargs)
    ```

See also

[**PEP 362**](https://peps.python.org/pep-0362/) - Function Signature Object.
:   The detailed specification, implementation details and examples.

## Classes and functions[Â¶](#classes-and-functions "Link to this heading")

inspect.getclasstree(*classes*, *unique=False*)[Â¶](#inspect.getclasstree "Link to this definition")
:   Arrange the given list of classes into a hierarchy of nested lists. Where a
    nested list appears, it contains classes derived from the class whose entry
    immediately precedes the list. Each entry is a 2-tuple containing a class and a
    tuple of its base classes. If the *unique* argument is true, exactly one entry
    appears in the returned structure for each class in the given list. Otherwise,
    classes using multiple inheritance and their descendants will appear multiple
    times.

inspect.getfullargspec(*func*)[Â¶](#inspect.getfullargspec "Link to this definition")
:   Get the names and default values of a Python functionâs parameters. A
    [named tuple](../glossary.html#term-named-tuple) is returned:

    `FullArgSpec(args, varargs, varkw, defaults, kwonlyargs, kwonlydefaults,
    annotations)`

    *args* is a list of the positional parameter names.
    *varargs* is the name of the `*` parameter or `None` if arbitrary
    positional arguments are not accepted.
    *varkw* is the name of the `**` parameter or `None` if arbitrary
    keyword arguments are not accepted.
    *defaults* is an *n*-tuple of default argument values corresponding to the
    last *n* positional parameters, or `None` if there are no such defaults
    defined.
    *kwonlyargs* is a list of keyword-only parameter names in declaration order.
    *kwonlydefaults* is a dictionary mapping parameter names from *kwonlyargs*
    to the default values used if no argument is supplied.
    *annotations* is a dictionary mapping parameter names to annotations.
    The special key `"return"` is used to report the function return value
    annotation (if any).

    Note that [`signature()`](#inspect.signature "inspect.signature") and
    [Signature Object](#inspect-signature-object) provide the recommended
    API for callable introspection, and support additional behaviours (like
    positional-only arguments) that are sometimes encountered in extension module
    APIs. This function is retained primarily for use in code that needs to
    maintain compatibility with the Python 2 `inspect` module API.

    Changed in version 3.4: This function is now based on [`signature()`](#inspect.signature "inspect.signature"), but still ignores
    `__wrapped__` attributes and includes the already bound first
    parameter in the signature output for bound methods.

    Changed in version 3.6: This method was previously documented as deprecated in favour of
    [`signature()`](#inspect.signature "inspect.signature") in Python 3.5, but that decision has been reversed
    in order to restore a clearly supported standard interface for
    single-source Python 2/3 code migrating away from the legacy
    `getargspec()` API.

    Changed in version 3.7: Python only explicitly guaranteed that it preserved the declaration
    order of keyword-only parameters as of version 3.7, although in practice
    this order had always been preserved in Python 3.

inspect.getargvalues(*frame*)[Â¶](#inspect.getargvalues "Link to this definition")
:   Get information about arguments passed into a particular frame. A
    [named tuple](../glossary.html#term-named-tuple) `ArgInfo(args, varargs, keywords, locals)` is
    returned. *args* is a list of the argument names. *varargs* and *keywords*
    are the names of the `*` and `**` arguments or `None`. *locals* is the
    locals dictionary of the given frame.

    Note

    This function was inadvertently marked as deprecated in Python 3.5.

inspect.formatargvalues(*args*[, *varargs*, *varkw*, *locals*, *formatarg*, *formatvarargs*, *formatvarkw*, *formatvalue*])[Â¶](#inspect.formatargvalues "Link to this definition")
:   Format a pretty argument spec from the four values returned by
    [`getargvalues()`](#inspect.getargvalues "inspect.getargvalues"). The format\* arguments are the corresponding optional
    formatting functions that are called to turn names and values into strings.

    Note

    This function was inadvertently marked as deprecated in Python 3.5.

inspect.getmro(*cls*)[Â¶](#inspect.getmro "Link to this definition")
:   Return a tuple of class clsâs base classes, including cls, in method resolution
    order. No class appears more than once in this tuple. Note that the method
    resolution order depends on clsâs type. Unless a very peculiar user-defined
    metatype is in use, cls will be the first element of the tuple.

inspect.getcallargs(*func*, */*, *\*args*, *\*\*kwds*)[Â¶](#inspect.getcallargs "Link to this definition")
:   Bind the *args* and *kwds* to the argument names of the Python function or
    method *func*, as if it was called with them. For bound methods, bind also the
    first argument (typically named `self`) to the associated instance. A dict
    is returned, mapping the argument names (including the names of the `*` and
    `**` arguments, if any) to their values from *args* and *kwds*. In case of
    invoking *func* incorrectly, i.e. whenever `func(*args, **kwds)` would raise
    an exception because of incompatible signature, an exception of the same type
    and the same or similar message is raised. For example:

    ```
    >>> from inspect import getcallargs
    >>> def f(a, b=1, *pos, **named):
    ...     pass
    ...
    >>> getcallargs(f, 1, 2, 3) == {'a': 1, 'named': {}, 'b': 2, 'pos': (3,)}
    True
    >>> getcallargs(f, a=2, x=4) == {'a': 2, 'named': {'x': 4}, 'b': 1, 'pos': ()}
    True
    >>> getcallargs(f)
    Traceback (most recent call last):
    ...
    TypeError: f() missing 1 required positional argument: 'a'
    ```

    Added in version 3.2.

    Deprecated since version 3.5: Use [`Signature.bind()`](#inspect.Signature.bind "inspect.Signature.bind") and [`Signature.bind_partial()`](#inspect.Signature.bind_partial "inspect.Signature.bind_partial") instead.

inspect.getclosurevars(*func*)[Â¶](#inspect.getclosurevars "Link to this definition")
:   Get the mapping of external name references in a Python function or
    method *func* to their current values. A
    [named tuple](../glossary.html#term-named-tuple) `ClosureVars(nonlocals, globals, builtins, unbound)`
    is returned. *nonlocals* maps referenced names to lexical closure
    variables, *globals* to the functionâs module globals and *builtins* to
    the builtins visible from the function body. *unbound* is the set of names
    referenced in the function that could not be resolved at all given the
    current module globals and builtins.

    [`TypeError`](exceptions.html#TypeError "TypeError") is raised if *func* is not a Python function or method.

    Added in version 3.3.

inspect.unwrap(*func*, *\**, *stop=None*)[Â¶](#inspect.unwrap "Link to this definition")
:   Get the object wrapped by *func*. It follows the chain of `__wrapped__`
    attributes returning the last object in the chain.

    *stop* is an optional callback accepting an object in the wrapper chain
    as its sole argument that allows the unwrapping to be terminated early if
    the callback returns a true value. If the callback never returns a true
    value, the last object in the chain is returned as usual. For example,
    [`signature()`](#inspect.signature "inspect.signature") uses this to stop unwrapping if any object in the
    chain has a `__signature__` attribute defined.

    [`ValueError`](exceptions.html#ValueError "ValueError") is raised if a cycle is encountered.

    Added in version 3.4.

inspect.get\_annotations(*obj*, *\**, *globals=None*, *locals=None*, *eval\_str=False*, *format=annotationlib.Format.VALUE*)[Â¶](#inspect.get_annotations "Link to this definition")
:   Compute the annotations dict for an object.

    This is an alias for [`annotationlib.get_annotations()`](annotationlib.html#annotationlib.get_annotations "annotationlib.get_annotations"); see the documentation
    of that function for more information.

    Caution

    This function may execute arbitrary code contained in annotations.
    See [Security implications of introspecting annotations](annotationlib.html#annotationlib-security) for more information.

    Added in version 3.10.

    Changed in version 3.14: This function is now an alias for [`annotationlib.get_annotations()`](annotationlib.html#annotationlib.get_annotations "annotationlib.get_annotations").
    Calling it as `inspect.get_annotations` will continue to work.

## The interpreter stack[Â¶](#the-interpreter-stack "Link to this heading")

Some of the following functions return
[`FrameInfo`](#inspect.FrameInfo "inspect.FrameInfo") objects. For backwards compatibility these objects allow
tuple-like operations on all attributes except `positions`. This behavior
is considered deprecated and may be removed in the future.

*class* inspect.FrameInfo[Â¶](#inspect.FrameInfo "Link to this definition")
:   frame[Â¶](#inspect.FrameInfo.frame "Link to this definition")
    :   The [frame object](../reference/datamodel.html#frame-objects) that the record corresponds to.

    filename[Â¶](#inspect.FrameInfo.filename "Link to this definition")
    :   The file name associated with the code being executed by the frame this record
        corresponds to.

    lineno[Â¶](#inspect.FrameInfo.lineno "Link to this definition")
    :   The line number of the current line associated with the code being
        executed by the frame this record corresponds to.

    function[Â¶](#inspect.FrameInfo.function "Link to this definition")
    :   The function name that is being executed by the frame this record corresponds to.

    code\_context[Â¶](#inspect.FrameInfo.code_context "Link to this definition")
    :   A list of lines of context from the source code thatâs being executed by the frame
        this record corresponds to.

    index[Â¶](#inspect.FrameInfo.index "Link to this definition")
    :   The index of the current line being executed in the [`code_context`](#inspect.FrameInfo.code_context "inspect.FrameInfo.code_context") list.

    positions[Â¶](#inspect.FrameInfo.positions "Link to this definition")
    :   A [`dis.Positions`](dis.html#dis.Positions "dis.Positions") object containing the start line number, end line
        number, start column offset, and end column offset associated with the
        instruction being executed by the frame this record corresponds to.

    Changed in version 3.5: Return a [named tuple](../glossary.html#term-named-tuple) instead of a [`tuple`](stdtypes.html#tuple "tuple").

    Changed in version 3.11: `FrameInfo` is now a class instance
    (that is backwards compatible with the previous [named tuple](../glossary.html#term-named-tuple)).

*class* inspect.Traceback[Â¶](#inspect.Traceback "Link to this definition")
:   filename[Â¶](#inspect.Traceback.filename "Link to this definition")
    :   The file name associated with the code being executed by the frame this traceback
        corresponds to.

    lineno[Â¶](#inspect.Traceback.lineno "Link to this definition")
    :   The line number of the current line associated with the code being
        executed by the frame this traceback corresponds to.

    function[Â¶](#inspect.Traceback.function "Link to this definition")
    :   The function name that is being executed by the frame this traceback corresponds to.

    code\_context[Â¶](#inspect.Traceback.code_context "Link to this definition")
    :   A list of lines of context from the source code thatâs being executed by the frame
        this traceback corresponds to.

    index[Â¶](#inspect.Traceback.index "Link to this definition")
    :   The index of the current line being executed in the [`code_context`](#inspect.Traceback.code_context "inspect.Traceback.code_context") list.

    positions[Â¶](#inspect.Traceback.positions "Link to this definition")
    :   A [`dis.Positions`](dis.html#dis.Positions "dis.Positions") object containing the start line number, end
        line number, start column offset, and end column offset associated with
        the instruction being executed by the frame this traceback corresponds
        to.

    Changed in version 3.11: `Traceback` is now a class instance
    (that is backwards compatible with the previous [named tuple](../glossary.html#term-named-tuple)).

Note

Keeping references to frame objects, as found in the first element of the frame
records these functions return, can cause your program to create reference
cycles. Once a reference cycle has been created, the lifespan of all objects
which can be accessed from the objects which form the cycle can become much
longer even if Pythonâs optional cycle detector is enabled. If such cycles must
be created, it is important to ensure they are explicitly broken to avoid the
delayed destruction of objects and increased memory consumption which occurs.

Though the cycle detector will catch these, destruction of the frames (and local
variables) can be made deterministic by removing the cycle in a
[`finally`](../reference/compound_stmts.html#finally) clause. This is also important if the cycle detector was
disabled when Python was compiled or using [`gc.disable()`](gc.html#gc.disable "gc.disable"). For example:

```
def handle_stackframe_without_leak():
    frame = inspect.currentframe()
    try:
        # do something with the frame
    finally:
        del frame
```

If you want to keep the frame around (for example to print a traceback
later), you can also break reference cycles by using the
[`frame.clear()`](../reference/datamodel.html#frame.clear "frame.clear") method.

The optional *context* argument supported by most of these functions specifies
the number of lines of context to return, which are centered around the current
line.

inspect.getframeinfo(*frame*, *context=1*)[Â¶](#inspect.getframeinfo "Link to this definition")
:   Get information about a frame or traceback object. A [`Traceback`](#inspect.Traceback "inspect.Traceback") object
    is returned.

    Changed in version 3.11: A [`Traceback`](#inspect.Traceback "inspect.Traceback") object is returned instead of a named tuple.

inspect.getouterframes(*frame*, *context=1*)[Â¶](#inspect.getouterframes "Link to this definition")
:   Get a list of [`FrameInfo`](#inspect.FrameInfo "inspect.FrameInfo") objects for a frame and all outer frames.
    These frames represent the calls that lead to the creation of *frame*. The
    first entry in the returned list represents *frame*; the last entry
    represents the outermost call on *frame*âs stack.

    Changed in version 3.5: A list of [named tuples](../glossary.html#term-named-tuple)
    `FrameInfo(frame, filename, lineno, function, code_context, index)`
    is returned.

    Changed in version 3.11: A list of [`FrameInfo`](#inspect.FrameInfo "inspect.FrameInfo") objects is returned.

inspect.getinnerframes(*traceback*, *context=1*)[Â¶](#inspect.getinnerframes "Link to this definition")
:   Get a list of [`FrameInfo`](#inspect.FrameInfo "inspect.FrameInfo") objects for a tracebackâs frame and all
    inner frames. These frames represent calls made as a consequence of *frame*.
    The first entry in the list represents *traceback*; the last entry represents
    where the exception was raised.

    Changed in version 3.5: A list of [named tuples](../glossary.html#term-named-tuple)
    `FrameInfo(frame, filename, lineno, function, code_context, index)`
    is returned.

    Changed in version 3.11: A list of [`FrameInfo`](#inspect.FrameInfo "inspect.FrameInfo") objects is returned.

inspect.currentframe()[Â¶](#inspect.currentframe "Link to this definition")
:   Return the frame object for the callerâs stack frame.

    **CPython implementation detail:** This function relies on Python stack frame support in the interpreter,
    which isnât guaranteed to exist in all implementations of Python. If
    running in an implementation without Python stack frame support this
    function returns `None`.

inspect.stack(*context=1*)[Â¶](#inspect.stack "Link to this definition")
:   Return a list of [`FrameInfo`](#inspect.FrameInfo "inspect.FrameInfo") objects for the callerâs stack. The
    first entry in the returned list represents the caller; the last entry
    represents the outermost call on the stack.

    Changed in version 3.5: A list of [named tuples](../glossary.html#term-named-tuple)
    `FrameInfo(frame, filename, lineno, function, code_context, index)`
    is returned.

    Changed in version 3.11: A list of [`FrameInfo`](#inspect.FrameInfo "inspect.FrameInfo") objects is returned.

inspect.trace(*context=1*)[Â¶](#inspect.trace "Link to this definition")
:   Return a list of [`FrameInfo`](#inspect.FrameInfo "inspect.FrameInfo") objects for the stack between the current
    frame and the frame in which an exception currently being handled was raised
    in. The first entry in the list represents the caller; the last entry
    represents where the exception was raised.

    Changed in version 3.5: A list of [named tuples](../glossary.html#term-named-tuple)
    `FrameInfo(frame, filename, lineno, function, code_context, index)`
    is returned.

    Changed in version 3.11: A list of [`FrameInfo`](#inspect.FrameInfo "inspect.FrameInfo") objects is returned.

## Fetching attributes statically[Â¶](#fetching-attributes-statically "Link to this heading")

Both [`getattr()`](functions.html#getattr "getattr") and [`hasattr()`](functions.html#hasattr "hasattr") can trigger code execution when
fetching or checking for the existence of attributes. Descriptors, like
properties, will be invoked and [`__getattr__()`](../reference/datamodel.html#object.__getattr__ "object.__getattr__") and
[`__getattribute__()`](../reference/datamodel.html#object.__getattribute__ "object.__getattribute__")
may be called.

For cases where you want passive introspection, like documentation tools, this
can be inconvenient. [`getattr_static()`](#inspect.getattr_static "inspect.getattr_static") has the same signature as [`getattr()`](functions.html#getattr "getattr")
but avoids executing code when it fetches attributes.

inspect.getattr\_static(*obj*, *attr*, *default=None*)[Â¶](#inspect.getattr_static "Link to this definition")
:   Retrieve attributes without triggering dynamic lookup via the
    descriptor protocol, [`__getattr__()`](../reference/datamodel.html#object.__getattr__ "object.__getattr__")
    or [`__getattribute__()`](../reference/datamodel.html#object.__getattribute__ "object.__getattribute__").

    Note: this function may not be able to retrieve all attributes
    that getattr can fetch (like dynamically created attributes)
    and may find attributes that getattr canât (like descriptors
    that raise AttributeError). It can also return descriptors objects
    instead of instance members.

    If the instance [`__dict__`](../reference/datamodel.html#object.__dict__ "object.__dict__") is shadowed by another member (for
    example a property) then this function will be unable to find instance
    members.

    Added in version 3.2.

[`getattr_static()`](#inspect.getattr_static "inspect.getattr_static") does not resolve descriptors, for example slot descriptors or
getset descriptors on objects implemented in C. The descriptor object
is returned instead of the underlying attribute.

You can handle these with code like the following. Note that
for arbitrary getset descriptors invoking these may trigger
code execution:

```
# example code for resolving the builtin descriptor types
class _foo:
    __slots__ = ['foo']

slot_descriptor = type(_foo.foo)
getset_descriptor = type(type(open(__file__)).name)
wrapper_descriptor = type(str.__dict__['__add__'])
descriptor_types = (slot_descriptor, getset_descriptor, wrapper_descriptor)

result = getattr_static(some_object, 'foo')
if type(result) in descriptor_types:
    try:
        result = result.__get__()
    except AttributeError:
        # descriptors can raise AttributeError to
        # indicate there is no underlying value
        # in which case the descriptor itself will
        # have to do
        pass
```

## Current State of Generators, Coroutines, and Asynchronous Generators[Â¶](#current-state-of-generators-coroutines-and-asynchronous-generators "Link to this heading")

When implementing coroutine schedulers and for other advanced uses of
generators, it is useful to determine whether a generator is currently
executing, is waiting to start or resume or execution, or has already
terminated. [`getgeneratorstate()`](#inspect.getgeneratorstate "inspect.getgeneratorstate") allows the current state of a
generator to be determined easily.

inspect.getgeneratorstate(*generator*)[Â¶](#inspect.getgeneratorstate "Link to this definition")
:   Get current state of a generator-iterator.

    Possible states are:

    * GEN\_CREATED: Waiting to start execution.
    * GEN\_RUNNING: Currently being executed by the interpreter.
    * GEN\_SUSPENDED: Currently suspended at a yield expression.
    * GEN\_CLOSED: Execution has completed.

    Added in version 3.2.

inspect.getcoroutinestate(*coroutine*)[Â¶](#inspect.getcoroutinestate "Link to this definition")
:   Get current state of a coroutine object. The function is intended to be
    used with coroutine objects created by [`async def`](../reference/compound_stmts.html#async-def) functions, but
    will accept any coroutine-like object that has `cr_running` and
    `cr_frame` attributes.

    Possible states are:

    * CORO\_CREATED: Waiting to start execution.
    * CORO\_RUNNING: Currently being executed by the interpreter.
    * CORO\_SUSPENDED: Currently suspended at an await expression.
    * CORO\_CLOSED: Execution has completed.

    Added in version 3.5.

inspect.getasyncgenstate(*agen*)[Â¶](#inspect.getasyncgenstate "Link to this definition")
:   Get current state of an asynchronous generator object. The function is
    intended to be used with asynchronous iterator objects created by
    [`async def`](../reference/compound_stmts.html#async-def) functions which use the [`yield`](../reference/simple_stmts.html#yield) statement,
    but will accept any asynchronous generator-like object that has
    `ag_running` and `ag_frame` attributes.

    Possible states are:

    * AGEN\_CREATED: Waiting to start execution.
    * AGEN\_RUNNING: Currently being executed by the interpreter.
    * AGEN\_SUSPENDED: Currently suspended at a yield expression.
    * AGEN\_CLOSED: Execution has completed.

    Added in version 3.12.

The current internal state of the generator can also be queried. This is
mostly useful for testing purposes, to ensure that internal state is being
updated as expected:

inspect.getgeneratorlocals(*generator*)[Â¶](#inspect.getgeneratorlocals "Link to this definition")
:   Get the mapping of live local variables in *generator* to their current
    values. A dictionary is returned that maps from variable names to values.
    This is the equivalent of calling [`locals()`](functions.html#locals "locals") in the body of the
    generator, and all the same caveats apply.

    If *generator* is a [generator](../glossary.html#term-generator) with no currently associated frame,
    then an empty dictionary is returned. [`TypeError`](exceptions.html#TypeError "TypeError") is raised if
    *generator* is not a Python generator object.

    **CPython implementation detail:** This function relies on the generator exposing a Python stack frame
    for introspection, which isnât guaranteed to be the case in all
    implementations of Python. In such cases, this function will always
    return an empty dictionary.

    Added in version 3.3.

inspect.getcoroutinelocals(*coroutine*)[Â¶](#inspect.getcoroutinelocals "Link to this definition")
:   This function is analogous to [`getgeneratorlocals()`](#inspect.getgeneratorlocals "inspect.getgeneratorlocals"), but
    works for coroutine objects created by [`async def`](../reference/compound_stmts.html#async-def) functions.

    Added in version 3.5.

inspect.getasyncgenlocals(*agen*)[Â¶](#inspect.getasyncgenlocals "Link to this definition")
:   This function is analogous to [`getgeneratorlocals()`](#inspect.getgeneratorlocals "inspect.getgeneratorlocals"), but
    works for asynchronous generator objects created by [`async def`](../reference/compound_stmts.html#async-def)
    functions which use the [`yield`](../reference/simple_stmts.html#yield) statement.

    Added in version 3.12.

## Code Objects Bit Flags[Â¶](#code-objects-bit-flags "Link to this heading")

Python code objects have a [`co_flags`](../reference/datamodel.html#codeobject.co_flags "codeobject.co_flags") attribute,
which is a bitmap of the following flags:

inspect.CO\_OPTIMIZED[Â¶](#inspect.CO_OPTIMIZED "Link to this definition")
:   The code object is optimized, using fast locals.

inspect.CO\_NEWLOCALS[Â¶](#inspect.CO_NEWLOCALS "Link to this definition")
:   If set, a new dict will be created for the frameâs [`f_locals`](../reference/datamodel.html#frame.f_locals "frame.f_locals")
    when the code object is executed.

inspect.CO\_VARARGS[Â¶](#inspect.CO_VARARGS "Link to this definition")
:   The code object has a variable positional parameter (`*args`-like).

inspect.CO\_VARKEYWORDS[Â¶](#inspect.CO_VARKEYWORDS "Link to this definition")
:   The code object has a variable keyword parameter (`**kwargs`-like).

inspect.CO\_NESTED[Â¶](#inspect.CO_NESTED "Link to this definition")
:   The flag is set when the code object is a nested function.

inspect.CO\_GENERATOR[Â¶](#inspect.CO_GENERATOR "Link to this definition")
:   The flag is set when the code object is a generator function, i.e.
    a generator object is returned when the code object is executed.

inspect.CO\_COROUTINE[Â¶](#inspect.CO_COROUTINE "Link to this definition")
:   The flag is set when the code object is a coroutine function.
    When the code object is executed it returns a coroutine object.
    See [**PEP 492**](https://peps.python.org/pep-0492/) for more details.

    Added in version 3.5.

inspect.CO\_ITERABLE\_COROUTINE[Â¶](#inspect.CO_ITERABLE_COROUTINE "Link to this definition")
:   The flag is used to transform generators into generator-based
    coroutines. Generator objects with this flag can be used in
    `await` expression, and can `yield from` coroutine objects.
    See [**PEP 492**](https://peps.python.org/pep-0492/) for more details.

    Added in version 3.5.

inspect.CO\_ASYNC\_GENERATOR[Â¶](#inspect.CO_ASYNC_GENERATOR "Link to this definition")
:   The flag is set when the code object is an asynchronous generator
    function. When the code object is executed it returns an
    asynchronous generator object. See [**PEP 525**](https://peps.python.org/pep-0525/) for more details.

    Added in version 3.6.

inspect.CO\_HAS\_DOCSTRING[Â¶](#inspect.CO_HAS_DOCSTRING "Link to this definition")
:   The flag is set when there is a docstring for the code object in
    the source code. If set, it will be the first item in
    [`co_consts`](../reference/datamodel.html#codeobject.co_consts "codeobject.co_consts").

    Added in version 3.14.

inspect.CO\_METHOD[Â¶](#inspect.CO_METHOD "Link to this definition")
:   The flag is set when the code object is a function defined in class
    scope.

    Added in version 3.14.

Note

The flags are specific to CPython, and may not be defined in other
Python implementations. Furthermore, the flags are an implementation
detail, and can be removed or deprecated in future Python releases.
Itâs recommended to use public APIs from the `inspect` module
for any introspection needs.

## Buffer flags[Â¶](#buffer-flags "Link to this heading")

*class* inspect.BufferFlags[Â¶](#inspect.BufferFlags "Link to this definition")
:   This is an [`enum.IntFlag`](enum.html#enum.IntFlag "enum.IntFlag") that represents the flags that
    can be passed to the [`__buffer__()`](../reference/datamodel.html#object.__buffer__ "object.__buffer__") method of objects
    implementing the [buffer protocol](../c-api/buffer.html#bufferobjects).

    The meaning of the flags is explained at [Buffer request types](../c-api/buffer.html#buffer-request-types).

    SIMPLE[Â¶](#inspect.BufferFlags.SIMPLE "Link to this definition")

    WRITABLE[Â¶](#inspect.BufferFlags.WRITABLE "Link to this definition")

    FORMAT[Â¶](#inspect.BufferFlags.FORMAT "Link to this definition")

    ND[Â¶](#inspect.BufferFlags.ND "Link to this definition")

    STRIDES[Â¶](#inspect.BufferFlags.STRIDES "Link to this definition")

    C\_CONTIGUOUS[Â¶](#inspect.BufferFlags.C_CONTIGUOUS "Link to this definition")

    F\_CONTIGUOUS[Â¶](#inspect.BufferFlags.F_CONTIGUOUS "Link to this definition")

    ANY\_CONTIGUOUS[Â¶](#inspect.BufferFlags.ANY_CONTIGUOUS "Link to this definition")

    INDIRECT[Â¶](#inspect.BufferFlags.INDIRECT "Link to this definition")

    CONTIG[Â¶](#inspect.BufferFlags.CONTIG "Link to this definition")

    CONTIG\_RO[Â¶](#inspect.BufferFlags.CONTIG_RO "Link to this definition")

    STRIDED[Â¶](#inspect.BufferFlags.STRIDED "Link to this definition")

    STRIDED\_RO[Â¶](#inspect.BufferFlags.STRIDED_RO "Link to this definition")

    RECORDS[Â¶](#inspect.BufferFlags.RECORDS "Link to this definition")

    RECORDS\_RO[Â¶](#inspect.BufferFlags.RECORDS_RO "Link to this definition")

    FULL[Â¶](#inspect.BufferFlags.FULL "Link to this definition")

    FULL\_RO[Â¶](#inspect.BufferFlags.FULL_RO "Link to this definition")

    READ[Â¶](#inspect.BufferFlags.READ "Link to this definition")

    WRITE[Â¶](#inspect.BufferFlags.WRITE "Link to this definition")

    Added in version 3.12.

## Command-line interface[Â¶](#command-line-interface "Link to this heading")

The `inspect` module also provides a basic introspection capability
from the command line.

By default, accepts the name of a module and prints the source of that
module. A class or function within the module can be printed instead by
appended a colon and the qualified name of the target object.

--details[Â¶](#cmdoption-inspect-details "Link to this definition")
:   Print information about the specified object rather than the source code
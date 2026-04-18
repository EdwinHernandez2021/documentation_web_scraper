# Module Objects[Â¶](#module-objects "Link to this heading")

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyModule\_Type[Â¶](#c.PyModule_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") represents the Python module type. This
    is exposed to Python programs as [`types.ModuleType`](../library/types.html#types.ModuleType "types.ModuleType").

int PyModule\_Check([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyModule_Check "Link to this definition")
:   Return true if *p* is a module object, or a subtype of a module object.
    This function always succeeds.

int PyModule\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyModule_CheckExact "Link to this definition")
:   Return true if *p* is a module object, but not a subtype of
    [`PyModule_Type`](#c.PyModule_Type "PyModule_Type"). This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyModule\_NewObject([PyObject](structures.html#c.PyObject "PyObject") \*name)[Â¶](#c.PyModule_NewObject "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.7.*

    Return a new module object with [`module.__name__`](../reference/datamodel.html#module.__name__ "module.__name__") set to *name*.
    The moduleâs `__name__`, [`__doc__`](../reference/datamodel.html#module.__doc__ "module.__doc__"),
    [`__package__`](../reference/datamodel.html#module.__package__ "module.__package__") and [`__loader__`](../reference/datamodel.html#module.__loader__ "module.__loader__") attributes are
    filled in (all but `__name__` are set to `None`). The caller is
    responsible for setting a [`__file__`](../reference/datamodel.html#module.__file__ "module.__file__") attribute.

    Return `NULL` with an exception set on error.

    Added in version 3.3.

    Changed in version 3.4: [`__package__`](../reference/datamodel.html#module.__package__ "module.__package__") and [`__loader__`](../reference/datamodel.html#module.__loader__ "module.__loader__") are now set to
    `None`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyModule\_New(const char \*name)[Â¶](#c.PyModule_New "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Similar to [`PyModule_NewObject()`](#c.PyModule_NewObject "PyModule_NewObject"), but the name is a UTF-8 encoded
    string instead of a Unicode object.

[PyObject](structures.html#c.PyObject "PyObject") \*PyModule\_GetDict([PyObject](structures.html#c.PyObject "PyObject") \*module)[Â¶](#c.PyModule_GetDict "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return the dictionary object that implements *module*âs namespace; this object
    is the same as the [`__dict__`](../reference/datamodel.html#object.__dict__ "object.__dict__") attribute of the module object.
    If *module* is not a module object (or a subtype of a module object),
    [`SystemError`](../library/exceptions.html#SystemError "SystemError") is raised and `NULL` is returned.

    It is recommended extensions use other `PyModule_*` and
    `PyObject_*` functions rather than directly manipulate a moduleâs
    [`__dict__`](../reference/datamodel.html#object.__dict__ "object.__dict__").

    The returned reference is borrowed from the module; it is valid until
    the module is destroyed.

[PyObject](structures.html#c.PyObject "PyObject") \*PyModule\_GetNameObject([PyObject](structures.html#c.PyObject "PyObject") \*module)[Â¶](#c.PyModule_GetNameObject "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.7.*

    Return *module*âs [`__name__`](../reference/datamodel.html#module.__name__ "module.__name__") value. If the module does not
    provide one, or if it is not a string, [`SystemError`](../library/exceptions.html#SystemError "SystemError") is raised and
    `NULL` is returned.

    Added in version 3.3.

const char \*PyModule\_GetName([PyObject](structures.html#c.PyObject "PyObject") \*module)[Â¶](#c.PyModule_GetName "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Similar to [`PyModule_GetNameObject()`](#c.PyModule_GetNameObject "PyModule_GetNameObject") but return the name encoded to
    `'utf-8'`.

    The returned buffer is only valid until the module is renamed or destroyed.
    Note that Python code may rename a module by setting its [`__name__`](../reference/datamodel.html#module.__name__ "module.__name__")
    attribute.

void \*PyModule\_GetState([PyObject](structures.html#c.PyObject "PyObject") \*module)[Â¶](#c.PyModule_GetState "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the âstateâ of the module, that is, a pointer to the block of memory
    allocated at module creation time, or `NULL`. See
    [`PyModuleDef.m_size`](#c.PyModuleDef.m_size "PyModuleDef.m_size").

[PyModuleDef](#c.PyModuleDef "PyModuleDef") \*PyModule\_GetDef([PyObject](structures.html#c.PyObject "PyObject") \*module)[Â¶](#c.PyModule_GetDef "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a pointer to the [`PyModuleDef`](#c.PyModuleDef "PyModuleDef") struct from which the module was
    created, or `NULL` if the module wasnât created from a definition.

    On error, return `NULL` with an exception set.
    Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to tell this case apart from a missing
    `PyModuleDef`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyModule\_GetFilenameObject([PyObject](structures.html#c.PyObject "PyObject") \*module)[Â¶](#c.PyModule_GetFilenameObject "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return the name of the file from which *module* was loaded using *module*âs
    [`__file__`](../reference/datamodel.html#module.__file__ "module.__file__") attribute. If this is not defined, or if it is not a
    string, raise [`SystemError`](../library/exceptions.html#SystemError "SystemError") and return `NULL`; otherwise return
    a reference to a Unicode object.

    Added in version 3.2.

const char \*PyModule\_GetFilename([PyObject](structures.html#c.PyObject "PyObject") \*module)[Â¶](#c.PyModule_GetFilename "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Similar to [`PyModule_GetFilenameObject()`](#c.PyModule_GetFilenameObject "PyModule_GetFilenameObject") but return the filename
    encoded to âutf-8â.

    The returned buffer is only valid until the moduleâs [`__file__`](../reference/datamodel.html#module.__file__ "module.__file__") attribute
    is reassigned or the module is destroyed.

    Deprecated since version 3.2: [`PyModule_GetFilename()`](#c.PyModule_GetFilename "PyModule_GetFilename") raises [`UnicodeEncodeError`](../library/exceptions.html#UnicodeEncodeError "UnicodeEncodeError") on
    unencodable filenames, use [`PyModule_GetFilenameObject()`](#c.PyModule_GetFilenameObject "PyModule_GetFilenameObject") instead.

# Module definitions[Â¶](#module-definitions "Link to this heading")

The functions in the previous section work on any module object, including
modules imported from Python code.

Modules defined using the C API typically use a *module definition*,
[`PyModuleDef`](#c.PyModuleDef "PyModuleDef") â a statically allocated, constant âdescriptionâ of
how a module should be created.

The definition is usually used to define an extensionâs âmainâ module object
(see [Defining extension modules](extension-modules.html#extension-modules) for details).
It is also used to
[create extension modules dynamically](#moduledef-dynamic).

Unlike [`PyModule_New()`](#c.PyModule_New "PyModule_New"), the definition allows management of
*module state* â a piece of memory that is allocated and cleared together
with the module object.
Unlike the moduleâs Python attributes, Python code cannot replace or delete
data stored in module state.

type PyModuleDef[Â¶](#c.PyModuleDef "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) (including all members).*

    The module definition struct, which holds all information needed to create
    a module object.
    This structure must be statically allocated (or be otherwise guaranteed
    to be valid while any modules created from it exist).
    Usually, there is only one variable of this type for each extension module.

    PyModuleDef\_Base m\_base[Â¶](#c.PyModuleDef.m_base "Link to this definition")
    :   Always initialize this member to `PyModuleDef_HEAD_INIT`.

    const char \*m\_name[Â¶](#c.PyModuleDef.m_name "Link to this definition")
    :   Name for the new module.

    const char \*m\_doc[Â¶](#c.PyModuleDef.m_doc "Link to this definition")
    :   Docstring for the module; usually a docstring variable created with
        [`PyDoc_STRVAR`](intro.html#c.PyDoc_STRVAR "PyDoc_STRVAR") is used.

    [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") m\_size[Â¶](#c.PyModuleDef.m_size "Link to this definition")
    :   Module state may be kept in a per-module memory area that can be
        retrieved with [`PyModule_GetState()`](#c.PyModule_GetState "PyModule_GetState"), rather than in static globals.
        This makes modules safe for use in multiple sub-interpreters.

        This memory area is allocated based on *m\_size* on module creation,
        and freed when the module object is deallocated, after the
        [`m_free`](#c.PyModuleDef.m_free "PyModuleDef.m_free") function has been called, if present.

        Setting it to a non-negative value means that the module can be
        re-initialized and specifies the additional amount of memory it requires
        for its state.

        Setting `m_size` to `-1` means that the module does not support
        sub-interpreters, because it has global state.
        Negative `m_size` is only allowed when using
        [legacy single-phase initialization](extension-modules.html#single-phase-initialization)
        or when [creating modules dynamically](#moduledef-dynamic).

        See [**PEP 3121**](https://peps.python.org/pep-3121/) for more details.

    [PyMethodDef](structures.html#c.PyMethodDef "PyMethodDef") \*m\_methods[Â¶](#c.PyModuleDef.m_methods "Link to this definition")
    :   A pointer to a table of module-level functions, described by
        [`PyMethodDef`](structures.html#c.PyMethodDef "PyMethodDef") values. Can be `NULL` if no functions are present.

    [PyModuleDef\_Slot](#c.PyModuleDef_Slot "PyModuleDef_Slot") \*m\_slots[Â¶](#c.PyModuleDef.m_slots "Link to this definition")
    :   An array of slot definitions for multi-phase initialization, terminated by
        a `{0, NULL}` entry.
        When using legacy single-phase initialization, *m\_slots* must be `NULL`.

        Changed in version 3.5: Prior to version 3.5, this member was always set to `NULL`,
        and was defined as:

        > [inquiry](gcsupport.html#c.inquiry "inquiry") m\_reload[Â¶](#c.PyModuleDef.m_slots.m_reload "Link to this definition")

    [traverseproc](gcsupport.html#c.traverseproc "traverseproc") m\_traverse[Â¶](#c.PyModuleDef.m_traverse "Link to this definition")
    :   A traversal function to call during GC traversal of the module object, or
        `NULL` if not needed.

        This function is not called if the module state was requested but is not
        allocated yet. This is the case immediately after the module is created
        and before the module is executed ([`Py_mod_exec`](#c.Py_mod_exec "Py_mod_exec") function). More
        precisely, this function is not called if [`m_size`](#c.PyModuleDef.m_size "PyModuleDef.m_size") is greater
        than 0 and the module state (as returned by [`PyModule_GetState()`](#c.PyModule_GetState "PyModule_GetState"))
        is `NULL`.

        Changed in version 3.9: No longer called before the module state is allocated.

    [inquiry](gcsupport.html#c.inquiry "inquiry") m\_clear[Â¶](#c.PyModuleDef.m_clear "Link to this definition")
    :   A clear function to call during GC clearing of the module object, or
        `NULL` if not needed.

        This function is not called if the module state was requested but is not
        allocated yet. This is the case immediately after the module is created
        and before the module is executed ([`Py_mod_exec`](#c.Py_mod_exec "Py_mod_exec") function). More
        precisely, this function is not called if [`m_size`](#c.PyModuleDef.m_size "PyModuleDef.m_size") is greater
        than 0 and the module state (as returned by [`PyModule_GetState()`](#c.PyModule_GetState "PyModule_GetState"))
        is `NULL`.

        Like [`PyTypeObject.tp_clear`](typeobj.html#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear"), this function is not *always*
        called before a module is deallocated. For example, when reference
        counting is enough to determine that an object is no longer used,
        the cyclic garbage collector is not involved and
        [`m_free`](#c.PyModuleDef.m_free "PyModuleDef.m_free") is called directly.

        Changed in version 3.9: No longer called before the module state is allocated.

    [freefunc](typeobj.html#c.freefunc "freefunc") m\_free[Â¶](#c.PyModuleDef.m_free "Link to this definition")
    :   A function to call during deallocation of the module object, or `NULL`
        if not needed.

        This function is not called if the module state was requested but is not
        allocated yet. This is the case immediately after the module is created
        and before the module is executed ([`Py_mod_exec`](#c.Py_mod_exec "Py_mod_exec") function). More
        precisely, this function is not called if [`m_size`](#c.PyModuleDef.m_size "PyModuleDef.m_size") is greater
        than 0 and the module state (as returned by [`PyModule_GetState()`](#c.PyModule_GetState "PyModule_GetState"))
        is `NULL`.

        Changed in version 3.9: No longer called before the module state is allocated.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyModuleDef\_Type[Â¶](#c.PyModuleDef_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.5.*

    The type of `PyModuleDef` objects.

## Module slots[Â¶](#module-slots "Link to this heading")

type PyModuleDef\_Slot[Â¶](#c.PyModuleDef_Slot "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) (including all members) since version 3.5.*

    int slot[Â¶](#c.PyModuleDef_Slot.slot "Link to this definition")
    :   A slot ID, chosen from the available values explained below.

    void \*value[Â¶](#c.PyModuleDef_Slot.value "Link to this definition")
    :   Value of the slot, whose meaning depends on the slot ID.

    Added in version 3.5.

The available slot types are:

Py\_mod\_create[Â¶](#c.Py_mod_create "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.5.*

    Specifies a function that is called to create the module object itself.
    The *value* pointer of this slot must point to a function of the signature:

    [PyObject](structures.html#c.PyObject "PyObject") \*create\_module([PyObject](structures.html#c.PyObject "PyObject") \*spec, [PyModuleDef](#c.PyModuleDef "PyModuleDef") \*def)[Â¶](#c.Py_mod_create.create_module "Link to this definition")

    The function receives a [`ModuleSpec`](../library/importlib.html#importlib.machinery.ModuleSpec "importlib.machinery.ModuleSpec")
    instance, as defined in [**PEP 451**](https://peps.python.org/pep-0451/), and the module definition.
    It should return a new module object, or set an error
    and return `NULL`.

    This function should be kept minimal. In particular, it should not
    call arbitrary Python code, as trying to import the same module again may
    result in an infinite loop.

    Multiple `Py_mod_create` slots may not be specified in one module
    definition.

    If `Py_mod_create` is not specified, the import machinery will create
    a normal module object using [`PyModule_New()`](#c.PyModule_New "PyModule_New"). The name is taken from
    *spec*, not the definition, to allow extension modules to dynamically adjust
    to their place in the module hierarchy and be imported under different
    names through symlinks, all while sharing a single module definition.

    There is no requirement for the returned object to be an instance of
    [`PyModule_Type`](#c.PyModule_Type "PyModule_Type"). Any type can be used, as long as it supports
    setting and getting import-related attributes.
    However, only `PyModule_Type` instances may be returned if the
    `PyModuleDef` has non-`NULL` `m_traverse`, `m_clear`,
    `m_free`; non-zero `m_size`; or slots other than `Py_mod_create`.

    Added in version 3.5.

Py\_mod\_exec[Â¶](#c.Py_mod_exec "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.5.*

    Specifies a function that is called to *execute* the module.
    This is equivalent to executing the code of a Python module: typically,
    this function adds classes and constants to the module.
    The signature of the function is:

    int exec\_module([PyObject](structures.html#c.PyObject "PyObject") \*module)[Â¶](#c.Py_mod_exec.exec_module "Link to this definition")

    If multiple `Py_mod_exec` slots are specified, they are processed in the
    order they appear in the *m\_slots* array.

    Added in version 3.5.

Py\_mod\_multiple\_interpreters[Â¶](#c.Py_mod_multiple_interpreters "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.12.*

    Specifies one of the following values:

    Py\_MOD\_MULTIPLE\_INTERPRETERS\_NOT\_SUPPORTED[Â¶](#c.Py_MOD_MULTIPLE_INTERPRETERS_NOT_SUPPORTED "Link to this definition")
    :   The module does not support being imported in subinterpreters.

    Py\_MOD\_MULTIPLE\_INTERPRETERS\_SUPPORTED[Â¶](#c.Py_MOD_MULTIPLE_INTERPRETERS_SUPPORTED "Link to this definition")
    :   The module supports being imported in subinterpreters,
        but only when they share the main interpreterâs GIL.
        (See [Isolating Extension Modules](../howto/isolating-extensions.html#isolating-extensions-howto).)

    Py\_MOD\_PER\_INTERPRETER\_GIL\_SUPPORTED[Â¶](#c.Py_MOD_PER_INTERPRETER_GIL_SUPPORTED "Link to this definition")
    :   The module supports being imported in subinterpreters,
        even when they have their own GIL.
        (See [Isolating Extension Modules](../howto/isolating-extensions.html#isolating-extensions-howto).)

    This slot determines whether or not importing this module
    in a subinterpreter will fail.

    Multiple `Py_mod_multiple_interpreters` slots may not be specified
    in one module definition.

    If `Py_mod_multiple_interpreters` is not specified, the import
    machinery defaults to `Py_MOD_MULTIPLE_INTERPRETERS_SUPPORTED`.

    Added in version 3.12.

Py\_mod\_gil[Â¶](#c.Py_mod_gil "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.13.*

    Specifies one of the following values:

    Py\_MOD\_GIL\_USED[Â¶](#c.Py_MOD_GIL_USED "Link to this definition")
    :   The module depends on the presence of the global interpreter lock (GIL),
        and may access global state without synchronization.

    Py\_MOD\_GIL\_NOT\_USED[Â¶](#c.Py_MOD_GIL_NOT_USED "Link to this definition")
    :   The module is safe to run without an active GIL.

    This slot is ignored by Python builds not configured with
    [`--disable-gil`](../using/configure.html#cmdoption-disable-gil). Otherwise, it determines whether or not importing
    this module will cause the GIL to be automatically enabled. See
    [Free-threaded CPython](../whatsnew/3.13.html#whatsnew313-free-threaded-cpython) for more detail.

    Multiple `Py_mod_gil` slots may not be specified in one module definition.

    If `Py_mod_gil` is not specified, the import machinery defaults to
    `Py_MOD_GIL_USED`.

    Added in version 3.13.

# Creating extension modules dynamically[Â¶](#creating-extension-modules-dynamically "Link to this heading")

The following functions may be used to create a module outside of an
extensionâs [initialization function](extension-modules.html#extension-export-hook).
They are also used in
[single-phase initialization](extension-modules.html#single-phase-initialization).

[PyObject](structures.html#c.PyObject "PyObject") \*PyModule\_Create([PyModuleDef](#c.PyModuleDef "PyModuleDef") \*def)[Â¶](#c.PyModule_Create "Link to this definition")
:   *Return value: New reference.*

    Create a new module object, given the definition in *def*.
    This is a macro that calls [`PyModule_Create2()`](#c.PyModule_Create2 "PyModule_Create2") with
    *module\_api\_version* set to [`PYTHON_API_VERSION`](#c.PYTHON_API_VERSION "PYTHON_API_VERSION"), or
    to [`PYTHON_ABI_VERSION`](#c.PYTHON_ABI_VERSION "PYTHON_ABI_VERSION") if using the
    [limited API](stable.html#limited-c-api).

[PyObject](structures.html#c.PyObject "PyObject") \*PyModule\_Create2([PyModuleDef](#c.PyModuleDef "PyModuleDef") \*def, int module\_api\_version)[Â¶](#c.PyModule_Create2 "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Create a new module object, given the definition in *def*, assuming the
    API version *module\_api\_version*. If that version does not match the version
    of the running interpreter, a [`RuntimeWarning`](../library/exceptions.html#RuntimeWarning "RuntimeWarning") is emitted.

    Return `NULL` with an exception set on error.

    This function does not support slots.
    The [`m_slots`](#c.PyModuleDef.m_slots "PyModuleDef.m_slots") member of *def* must be `NULL`.

    Note

    Most uses of this function should be using [`PyModule_Create()`](#c.PyModule_Create "PyModule_Create")
    instead; only use this if you are sure you need it.

[PyObject](structures.html#c.PyObject "PyObject") \*PyModule\_FromDefAndSpec([PyModuleDef](#c.PyModuleDef "PyModuleDef") \*def, [PyObject](structures.html#c.PyObject "PyObject") \*spec)[Â¶](#c.PyModule_FromDefAndSpec "Link to this definition")
:   *Return value: New reference.*

    This macro calls [`PyModule_FromDefAndSpec2()`](#c.PyModule_FromDefAndSpec2 "PyModule_FromDefAndSpec2") with
    *module\_api\_version* set to [`PYTHON_API_VERSION`](#c.PYTHON_API_VERSION "PYTHON_API_VERSION"), or
    to [`PYTHON_ABI_VERSION`](#c.PYTHON_ABI_VERSION "PYTHON_ABI_VERSION") if using the
    [limited API](stable.html#limited-c-api).

    Added in version 3.5.

[PyObject](structures.html#c.PyObject "PyObject") \*PyModule\_FromDefAndSpec2([PyModuleDef](#c.PyModuleDef "PyModuleDef") \*def, [PyObject](structures.html#c.PyObject "PyObject") \*spec, int module\_api\_version)[Â¶](#c.PyModule_FromDefAndSpec2 "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.7.*

    Create a new module object, given the definition in *def* and the
    ModuleSpec *spec*, assuming the API version *module\_api\_version*.
    If that version does not match the version of the running interpreter,
    a [`RuntimeWarning`](../library/exceptions.html#RuntimeWarning "RuntimeWarning") is emitted.

    Return `NULL` with an exception set on error.

    Note that this does not process execution slots ([`Py_mod_exec`](#c.Py_mod_exec "Py_mod_exec")).
    Both `PyModule_FromDefAndSpec` and `PyModule_ExecDef` must be called
    to fully initialize a module.

    Note

    Most uses of this function should be using [`PyModule_FromDefAndSpec()`](#c.PyModule_FromDefAndSpec "PyModule_FromDefAndSpec")
    instead; only use this if you are sure you need it.

    Added in version 3.5.

int PyModule\_ExecDef([PyObject](structures.html#c.PyObject "PyObject") \*module, [PyModuleDef](#c.PyModuleDef "PyModuleDef") \*def)[Â¶](#c.PyModule_ExecDef "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.7.*

    Process any execution slots ([`Py_mod_exec`](#c.Py_mod_exec "Py_mod_exec")) given in *def*.

    Added in version 3.5.

PYTHON\_API\_VERSION[Â¶](#c.PYTHON_API_VERSION "Link to this definition")
:   The C API version. Defined for backwards compatibility.

    Currently, this constant is not updated in new Python versions, and is not
    useful for versioning. This may change in the future.

PYTHON\_ABI\_VERSION[Â¶](#c.PYTHON_ABI_VERSION "Link to this definition")
:   Defined as `3` for backwards compatibility.

    Currently, this constant is not updated in new Python versions, and is not
    useful for versioning. This may change in the future.

# Support functions[Â¶](#support-functions "Link to this heading")

The following functions are provided to help initialize a module
state.
They are intended for a moduleâs execution slots ([`Py_mod_exec`](#c.Py_mod_exec "Py_mod_exec")),
the initialization function for legacy [single-phase initialization](extension-modules.html#single-phase-initialization),
or code that creates modules dynamically.

int PyModule\_AddObjectRef([PyObject](structures.html#c.PyObject "PyObject") \*module, const char \*name, [PyObject](structures.html#c.PyObject "PyObject") \*value)[Â¶](#c.PyModule_AddObjectRef "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Add an object to *module* as *name*. This is a convenience function which
    can be used from the moduleâs initialization function.

    On success, return `0`. On error, raise an exception and return `-1`.

    Example usage:

    ```
    static int
    add_spam(PyObject *module, int value)
    {
        PyObject *obj = PyLong_FromLong(value);
        if (obj == NULL) {
            return -1;
        }
        int res = PyModule_AddObjectRef(module, "spam", obj);
        Py_DECREF(obj);
        return res;
     }
    ```

    To be convenient, the function accepts `NULL` *value* with an exception
    set. In this case, return `-1` and just leave the raised exception
    unchanged.

    The example can also be written without checking explicitly if *obj* is
    `NULL`:

    ```
    static int
    add_spam(PyObject *module, int value)
    {
        PyObject *obj = PyLong_FromLong(value);
        int res = PyModule_AddObjectRef(module, "spam", obj);
        Py_XDECREF(obj);
        return res;
     }
    ```

    Note that `Py_XDECREF()` should be used instead of `Py_DECREF()` in
    this case, since *obj* can be `NULL`.

    The number of different *name* strings passed to this function
    should be kept small, usually by only using statically allocated strings
    as *name*.
    For names that arenât known at compile time, prefer calling
    [`PyUnicode_FromString()`](unicode.html#c.PyUnicode_FromString "PyUnicode_FromString") and [`PyObject_SetAttr()`](object.html#c.PyObject_SetAttr "PyObject_SetAttr") directly.
    For more details, see [`PyUnicode_InternFromString()`](unicode.html#c.PyUnicode_InternFromString "PyUnicode_InternFromString"), which may be
    used internally to create a key object.

    Added in version 3.10.

int PyModule\_Add([PyObject](structures.html#c.PyObject "PyObject") \*module, const char \*name, [PyObject](structures.html#c.PyObject "PyObject") \*value)[Â¶](#c.PyModule_Add "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.13.*

    Similar to [`PyModule_AddObjectRef()`](#c.PyModule_AddObjectRef "PyModule_AddObjectRef"), but âstealsâ a reference
    to *value*.
    It can be called with a result of function that returns a new reference
    without bothering to check its result or even saving it to a variable.

    Example usage:

    ```
    if (PyModule_Add(module, "spam", PyBytes_FromString(value)) < 0) {
        goto error;
    }
    ```

    Added in version 3.13.

int PyModule\_AddObject([PyObject](structures.html#c.PyObject "PyObject") \*module, const char \*name, [PyObject](structures.html#c.PyObject "PyObject") \*value)[Â¶](#c.PyModule_AddObject "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Similar to [`PyModule_AddObjectRef()`](#c.PyModule_AddObjectRef "PyModule_AddObjectRef"), but steals a reference to
    *value* on success (if it returns `0`).

    The new [`PyModule_Add()`](#c.PyModule_Add "PyModule_Add") or [`PyModule_AddObjectRef()`](#c.PyModule_AddObjectRef "PyModule_AddObjectRef")
    functions are recommended, since it is
    easy to introduce reference leaks by misusing the
    [`PyModule_AddObject()`](#c.PyModule_AddObject "PyModule_AddObject") function.

    Note

    Unlike other functions that steal references, `PyModule_AddObject()`
    only releases the reference to *value* **on success**.

    This means that its return value must be checked, and calling code must
    [`Py_XDECREF()`](refcounting.html#c.Py_XDECREF "Py_XDECREF") *value* manually on error.

    Example usage:

    ```
    PyObject *obj = PyBytes_FromString(value);
    if (PyModule_AddObject(module, "spam", obj) < 0) {
        // If 'obj' is not NULL and PyModule_AddObject() failed,
        // 'obj' strong reference must be deleted with Py_XDECREF().
        // If 'obj' is NULL, Py_XDECREF() does nothing.
        Py_XDECREF(obj);
        goto error;
    }
    // PyModule_AddObject() stole a reference to obj:
    // Py_XDECREF(obj) is not needed here.
    ```

    Deprecated since version 3.13: [`PyModule_AddObject()`](#c.PyModule_AddObject "PyModule_AddObject") is [soft deprecated](../glossary.html#term-soft-deprecated).

int PyModule\_AddIntConstant([PyObject](structures.html#c.PyObject "PyObject") \*module, const char \*name, long value)[Â¶](#c.PyModule_AddIntConstant "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Add an integer constant to *module* as *name*. This convenience function can be
    used from the moduleâs initialization function.
    Return `-1` with an exception set on error, `0` on success.

    This is a convenience function that calls [`PyLong_FromLong()`](long.html#c.PyLong_FromLong "PyLong_FromLong") and
    [`PyModule_AddObjectRef()`](#c.PyModule_AddObjectRef "PyModule_AddObjectRef"); see their documentation for details.

int PyModule\_AddStringConstant([PyObject](structures.html#c.PyObject "PyObject") \*module, const char \*name, const char \*value)[Â¶](#c.PyModule_AddStringConstant "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Add a string constant to *module* as *name*. This convenience function can be
    used from the moduleâs initialization function. The string *value* must be
    `NULL`-terminated.
    Return `-1` with an exception set on error, `0` on success.

    This is a convenience function that calls
    [`PyUnicode_InternFromString()`](unicode.html#c.PyUnicode_InternFromString "PyUnicode_InternFromString") and [`PyModule_AddObjectRef()`](#c.PyModule_AddObjectRef "PyModule_AddObjectRef");
    see their documentation for details.

PyModule\_AddIntMacro(module, macro)[Â¶](#c.PyModule_AddIntMacro "Link to this definition")
:   Add an int constant to *module*. The name and the value are taken from
    *macro*. For example `PyModule_AddIntMacro(module, AF_INET)` adds the int
    constant *AF\_INET* with the value of *AF\_INET* to *module*.
    Return `-1` with an exception set on error, `0` on success.

PyModule\_AddStringMacro(module, macro)[Â¶](#c.PyModule_AddStringMacro "Link to this definition")
:   Add a string constant to *module*.

int PyModule\_AddType([PyObject](structures.html#c.PyObject "PyObject") \*module, [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyModule_AddType "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Add a type object to *module*.
    The type object is finalized by calling internally [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready").
    The name of the type object is taken from the last component of
    [`tp_name`](typeobj.html#c.PyTypeObject.tp_name "PyTypeObject.tp_name") after dot.
    Return `-1` with an exception set on error, `0` on success.

    Added in version 3.9.

int PyModule\_AddFunctions([PyObject](structures.html#c.PyObject "PyObject") \*module, [PyMethodDef](structures.html#c.PyMethodDef "PyMethodDef") \*functions)[Â¶](#c.PyModule_AddFunctions "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.7.*

    Add the functions from the `NULL` terminated *functions* array to *module*.
    Refer to the [`PyMethodDef`](structures.html#c.PyMethodDef "PyMethodDef") documentation for details on individual
    entries (due to the lack of a shared module namespace, module level
    âfunctionsâ implemented in C typically receive the module as their first
    parameter, making them similar to instance methods on Python classes).

    This function is called automatically when creating a module from
    `PyModuleDef` (such as when using [Multi-phase initialization](extension-modules.html#multi-phase-initialization),
    `PyModule_Create`, or `PyModule_FromDefAndSpec`).
    Some module authors may prefer defining functions in multiple
    [`PyMethodDef`](structures.html#c.PyMethodDef "PyMethodDef") arrays; in that case they should call this function
    directly.

    The *functions* array must be statically allocated (or otherwise guaranteed
    to outlive the module object).

    Added in version 3.5.

int PyModule\_SetDocString([PyObject](structures.html#c.PyObject "PyObject") \*module, const char \*docstring)[Â¶](#c.PyModule_SetDocString "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.7.*

    Set the docstring for *module* to *docstring*.
    This function is called automatically when creating a module from
    `PyModuleDef` (such as when using [Multi-phase initialization](extension-modules.html#multi-phase-initialization),
    `PyModule_Create`, or `PyModule_FromDefAndSpec`).

    Return `0` on success.
    Return `-1` with an exception set on error.

    Added in version 3.5.

int PyUnstable\_Module\_SetGIL([PyObject](structures.html#c.PyObject "PyObject") \*module, void \*gil)[Â¶](#c.PyUnstable_Module_SetGIL "Link to this definition")
:   *This is [Unstable API](stable.html#unstable-c-api). It may change without warning in minor releases.*

    Indicate that *module* does or does not support running without the global
    interpreter lock (GIL), using one of the values from
    [`Py_mod_gil`](#c.Py_mod_gil "Py_mod_gil"). It must be called during *module*âs initialization
    function when using [Legacy single-phase initialization](extension-modules.html#single-phase-initialization).
    If this function is not called during module initialization, the
    import machinery assumes the module does not support running without the
    GIL. This function is only available in Python builds configured with
    [`--disable-gil`](../using/configure.html#cmdoption-disable-gil).
    Return `-1` with an exception set on error, `0` on success.

    Added in version 3.13.

## Module lookup (single-phase initialization)[Â¶](#module-lookup-single-phase-initialization "Link to this heading")

The legacy [single-phase initialization](extension-modules.html#single-phase-initialization)
initialization scheme creates singleton modules that can be looked up
in the context of the current interpreter. This allows the module object to be
retrieved later with only a reference to the module definition.

These functions will not work on modules created using multi-phase initialization,
since multiple such modules can be created from a single definition.

[PyObject](structures.html#c.PyObject "PyObject") \*PyState\_FindModule([PyModuleDef](#c.PyModuleDef "PyModuleDef") \*def)[Â¶](#c.PyState_FindModule "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the module object that was created from *def* for the current interpreter.
    This method requires that the module object has been attached to the interpreter state with
    [`PyState_AddModule()`](#c.PyState_AddModule "PyState_AddModule") beforehand. In case the corresponding module object is not
    found or has not been attached to the interpreter state yet, it returns `NULL`.

int PyState\_AddModule([PyObject](structures.html#c.PyObject "PyObject") \*module, [PyModuleDef](#c.PyModuleDef "PyModuleDef") \*def)[Â¶](#c.PyState_AddModule "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.3.*

    Attaches the module object passed to the function to the interpreter state. This allows
    the module object to be accessible via [`PyState_FindModule()`](#c.PyState_FindModule "PyState_FindModule").

    Only effective on modules created using single-phase initialization.

    Python calls `PyState_AddModule` automatically after importing a module
    that uses [single-phase initialization](extension-modules.html#single-phase-initialization),
    so it is unnecessary (but harmless) to call it from module initialization
    code. An explicit call is needed only if the moduleâs own init code
    subsequently calls `PyState_FindModule`.
    The function is mainly intended for implementing alternative import
    mechanisms (either by calling it directly, or by referring to its
    implementation for details of the required state updates).

    If a module was attached previously using the same *def*, it is replaced
    by the new *module*.

    The caller must have an [attached thread state](../glossary.html#term-attached-thread-state).

    Return `-1` with an exception set on error, `0` on success.

    Added in version 3.3.

int PyState\_RemoveModule([PyModuleDef](#c.PyModuleDef "PyModuleDef") \*def)[Â¶](#c.PyState_RemoveModule "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.3.*

    Removes the module object created from *def* from the interpreter state.
    Return `-1` with an exception set on error, `0` on success.

    The caller must have an [attached thread state](../glossary.html#term-attached-thread-state).

    Added in version 3.3.
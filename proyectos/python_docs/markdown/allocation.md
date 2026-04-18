# Allocating Objects on the Heap[Â¶](#allocating-objects-on-the-heap "Link to this heading")

[PyObject](structures.html#c.PyObject "PyObject") \*\_PyObject\_New([PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c._PyObject_New "Link to this definition")
:   *Return value: New reference.*

[PyVarObject](structures.html#c.PyVarObject "PyVarObject") \*\_PyObject\_NewVar([PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*type, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") size)[Â¶](#c._PyObject_NewVar "Link to this definition")
:   *Return value: New reference.*

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_Init([PyObject](structures.html#c.PyObject "PyObject") \*op, [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyObject_Init "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable).*

    Initialize a newly allocated object *op* with its type and initial
    reference. Returns the initialized object. Other fields of the object are
    not initialized. Despite its name, this function is unrelated to the
    objectâs [`__init__()`](../reference/datamodel.html#object.__init__ "object.__init__") method ([`tp_init`](typeobj.html#c.PyTypeObject.tp_init "PyTypeObject.tp_init")
    slot). Specifically, this function does **not** call the objectâs
    `__init__()` method.

    In general, consider this function to be a low-level routine. Use
    [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") where possible.
    For implementing `tp_alloc` for your type, prefer
    [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc") or [`PyObject_New()`](#c.PyObject_New "PyObject_New").

    Note

    This function only initializes the objectâs memory corresponding to the
    initial [`PyObject`](structures.html#c.PyObject "PyObject") structure. It does not zero the rest.

[PyVarObject](structures.html#c.PyVarObject "PyVarObject") \*PyObject\_InitVar([PyVarObject](structures.html#c.PyVarObject "PyVarObject") \*op, [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*type, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") size)[Â¶](#c.PyObject_InitVar "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable).*

    This does everything [`PyObject_Init()`](#c.PyObject_Init "PyObject_Init") does, and also initializes the
    length information for a variable-size object.

    Note

    This function only initializes some of the objectâs memory. It does not
    zero the rest.

PyObject\_New(TYPE, typeobj)[Â¶](#c.PyObject_New "Link to this definition")
:   Allocates a new Python object using the C structure type *TYPE* and the
    Python type object *typeobj* (`PyTypeObject*`) by calling
    [`PyObject_Malloc()`](memory.html#c.PyObject_Malloc "PyObject_Malloc") to allocate memory and initializing it like
    [`PyObject_Init()`](#c.PyObject_Init "PyObject_Init"). The caller will own the only reference to the
    object (i.e. its reference count will be one).

    Avoid calling this directly to allocate memory for an object; call the typeâs
    [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") slot instead.

    When populating a typeâs [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") slot,
    [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc") is preferred over a custom function that
    simply calls this macro.

    This macro does not call [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc"),
    [`tp_new`](typeobj.html#c.PyTypeObject.tp_new "PyTypeObject.tp_new") ([`__new__()`](../reference/datamodel.html#object.__new__ "object.__new__")), or
    [`tp_init`](typeobj.html#c.PyTypeObject.tp_init "PyTypeObject.tp_init") ([`__init__()`](../reference/datamodel.html#object.__init__ "object.__init__")).

    This cannot be used for objects with [`Py_TPFLAGS_HAVE_GC`](typeobj.html#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") set in
    [`tp_flags`](typeobj.html#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags"); use [`PyObject_GC_New`](gcsupport.html#c.PyObject_GC_New "PyObject_GC_New") instead.

    Memory allocated by this macro must be freed with [`PyObject_Free()`](memory.html#c.PyObject_Free "PyObject_Free")
    (usually called via the objectâs [`tp_free`](typeobj.html#c.PyTypeObject.tp_free "PyTypeObject.tp_free") slot).

    Note

    The returned memory is not guaranteed to have been completely zeroed
    before it was initialized.

    Note

    This macro does not construct a fully initialized object of the given
    type; it merely allocates memory and prepares it for further
    initialization by [`tp_init`](typeobj.html#c.PyTypeObject.tp_init "PyTypeObject.tp_init"). To construct a
    fully initialized object, call *typeobj* instead. For example:

    ```
    PyObject *foo = PyObject_CallNoArgs((PyObject *)&PyFoo_Type);
    ```

    See also

    * [`PyObject_Free()`](memory.html#c.PyObject_Free "PyObject_Free")
    * [`PyObject_GC_New`](gcsupport.html#c.PyObject_GC_New "PyObject_GC_New")
    * [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc")
    * [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc")

PyObject\_NewVar(TYPE, typeobj, size)[Â¶](#c.PyObject_NewVar "Link to this definition")
:   Like [`PyObject_New`](#c.PyObject_New "PyObject_New") except:

    * It allocates enough memory for the *TYPE* structure plus *size*
      (`Py_ssize_t`) fields of the size given by the
      [`tp_itemsize`](typeobj.html#c.PyTypeObject.tp_itemsize "PyTypeObject.tp_itemsize") field of *typeobj*.
    * The memory is initialized like [`PyObject_InitVar()`](#c.PyObject_InitVar "PyObject_InitVar").

    This is useful for implementing objects like tuples, which are able to
    determine their size at construction time. Embedding the array of fields
    into the same allocation decreases the number of allocations, improving the
    memory management efficiency.

    Avoid calling this directly to allocate memory for an object; call the typeâs
    [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") slot instead.

    When populating a typeâs [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") slot,
    [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc") is preferred over a custom function that
    simply calls this macro.

    This cannot be used for objects with [`Py_TPFLAGS_HAVE_GC`](typeobj.html#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") set in
    [`tp_flags`](typeobj.html#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags"); use [`PyObject_GC_NewVar`](gcsupport.html#c.PyObject_GC_NewVar "PyObject_GC_NewVar")
    instead.

    Memory allocated by this function must be freed with [`PyObject_Free()`](memory.html#c.PyObject_Free "PyObject_Free")
    (usually called via the objectâs [`tp_free`](typeobj.html#c.PyTypeObject.tp_free "PyTypeObject.tp_free") slot).

    Note

    The returned memory is not guaranteed to have been completely zeroed
    before it was initialized.

    Note

    This macro does not construct a fully initialized object of the given
    type; it merely allocates memory and prepares it for further
    initialization by [`tp_init`](typeobj.html#c.PyTypeObject.tp_init "PyTypeObject.tp_init"). To construct a
    fully initialized object, call *typeobj* instead. For example:

    ```
    PyObject *list_instance = PyObject_CallNoArgs((PyObject *)&PyList_Type);
    ```

    See also

    * [`PyObject_Free()`](memory.html#c.PyObject_Free "PyObject_Free")
    * [`PyObject_GC_NewVar`](gcsupport.html#c.PyObject_GC_NewVar "PyObject_GC_NewVar")
    * [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc")
    * [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc")

[PyObject](structures.html#c.PyObject "PyObject") \_Py\_NoneStruct[Â¶](#c._Py_NoneStruct "Link to this definition")
:   Object which is visible in Python as `None`. This should only be accessed
    using the [`Py_None`](none.html#c.Py_None "Py_None") macro, which evaluates to a pointer to this
    object.

See also

[Module Objects](module.html#moduleobjects)
:   To allocate and create extension modules.

## Deprecated aliases[Â¶](#deprecated-aliases "Link to this heading")

These are [soft deprecated](../glossary.html#term-soft-deprecated) aliases to existing functions and macros.
They exist solely for backwards compatibility.

| Deprecated alias | Function |
| --- | --- |
| PyObject\_NEW(type, typeobj)[Â¶](#c.PyObject_NEW "Link to this definition") | [`PyObject_New`](#c.PyObject_New "PyObject_New") |
| PyObject\_NEW\_VAR(type, typeobj, n)[Â¶](#c.PyObject_NEW_VAR "Link to this definition") | [`PyObject_NewVar`](#c.PyObject_NewVar "PyObject_NewVar") |
| PyObject\_INIT(op, typeobj)[Â¶](#c.PyObject_INIT "Link to this definition") | [`PyObject_Init()`](#c.PyObject_Init "PyObject_Init") |
| PyObject\_INIT\_VAR(op, typeobj, n)[Â¶](#c.PyObject_INIT_VAR "Link to this definition") | [`PyObject_InitVar()`](#c.PyObject_InitVar "PyObject_InitVar") |
| PyObject\_MALLOC(n)[Â¶](#c.PyObject_MALLOC "Link to this definition") | [`PyObject_Malloc()`](memory.html#c.PyObject_Malloc "PyObject_Malloc") |
| PyObject\_REALLOC(p, n)[Â¶](#c.PyObject_REALLOC "Link to this definition") | [`PyObject_Realloc()`](memory.html#c.PyObject_Realloc "PyObject_Realloc") |
| PyObject\_FREE(p)[Â¶](#c.PyObject_FREE "Link to this definition") | [`PyObject_Free()`](memory.html#c.PyObject_Free "PyObject_Free") |
| PyObject\_DEL(p)[Â¶](#c.PyObject_DEL "Link to this definition") | [`PyObject_Free()`](memory.html#c.PyObject_Free "PyObject_Free") |
| PyObject\_Del(p)[Â¶](#c.PyObject_Del "Link to this definition") | [`PyObject_Free()`](memory.html#c.PyObject_Free "PyObject_Free") |
# Type Objects[Â¶](#type-objects "Link to this heading")

type PyTypeObject[Â¶](#c.PyTypeObject "Link to this definition")
:   *Part of the [Limited API](stable.html#stable) (as an opaque struct).*

    The C structure of the objects used to describe built-in types.

[PyTypeObject](#c.PyTypeObject "PyTypeObject") PyType\_Type[Â¶](#c.PyType_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This is the type object for type objects; it is the same object as
    [`type`](../library/functions.html#type "type") in the Python layer.

int PyType\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyType_Check "Link to this definition")
:   Return non-zero if the object *o* is a type object, including instances of
    types derived from the standard type object. Return 0 in all other cases.
    This function always succeeds.

int PyType\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyType_CheckExact "Link to this definition")
:   Return non-zero if the object *o* is a type object, but not a subtype of
    the standard type object. Return 0 in all other cases. This function
    always succeeds.

unsigned int PyType\_ClearCache()[Â¶](#c.PyType_ClearCache "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Clear the internal lookup cache. Return the current version tag.

unsigned long PyType\_GetFlags([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyType_GetFlags "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the [`tp_flags`](typeobj.html#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags") member of *type*. This function is primarily
    meant for use with `Py_LIMITED_API`; the individual flag bits are
    guaranteed to be stable across Python releases, but access to
    `tp_flags` itself is not part of the [limited API](stable.html#limited-c-api).

    Added in version 3.2.

    Changed in version 3.4: The return type is now `unsigned long` rather than `long`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_GetDict([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyType_GetDict "Link to this definition")
:   Return the type objectâs internal namespace, which is otherwise only
    exposed via a read-only proxy ([`cls.__dict__`](../reference/datamodel.html#type.__dict__ "type.__dict__")).
    This is a
    replacement for accessing [`tp_dict`](typeobj.html#c.PyTypeObject.tp_dict "PyTypeObject.tp_dict") directly.
    The returned dictionary must be treated as read-only.

    This function is meant for specific embedding and language-binding cases,
    where direct access to the dict is necessary and indirect access
    (e.g. via the proxy or [`PyObject_GetAttr()`](object.html#c.PyObject_GetAttr "PyObject_GetAttr")) isnât adequate.

    Extension modules should continue to use `tp_dict`,
    directly or indirectly, when setting up their own types.

    Added in version 3.12.

void PyType\_Modified([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyType_Modified "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Invalidate the internal lookup cache for the type and all of its
    subtypes. This function must be called after any manual
    modification of the attributes or base classes of the type.

int PyType\_AddWatcher([PyType\_WatchCallback](#c.PyType_WatchCallback "PyType_WatchCallback") callback)[Â¶](#c.PyType_AddWatcher "Link to this definition")
:   Register *callback* as a type watcher. Return a non-negative integer ID
    which must be passed to future calls to [`PyType_Watch()`](#c.PyType_Watch "PyType_Watch"). In case of
    error (e.g. no more watcher IDs available), return `-1` and set an
    exception.

    In free-threaded builds, [`PyType_AddWatcher()`](#c.PyType_AddWatcher "PyType_AddWatcher") is not thread-safe,
    so it must be called at start up (before spawning the first thread).

    Added in version 3.12.

int PyType\_ClearWatcher(int watcher\_id)[Â¶](#c.PyType_ClearWatcher "Link to this definition")
:   Clear watcher identified by *watcher\_id* (previously returned from
    [`PyType_AddWatcher()`](#c.PyType_AddWatcher "PyType_AddWatcher")). Return `0` on success, `-1` on error (e.g.
    if *watcher\_id* was never registered.)

    An extension should never call `PyType_ClearWatcher` with a *watcher\_id*
    that was not returned to it by a previous call to
    [`PyType_AddWatcher()`](#c.PyType_AddWatcher "PyType_AddWatcher").

    Added in version 3.12.

int PyType\_Watch(int watcher\_id, [PyObject](structures.html#c.PyObject "PyObject") \*type)[Â¶](#c.PyType_Watch "Link to this definition")
:   Mark *type* as watched. The callback granted *watcher\_id* by
    [`PyType_AddWatcher()`](#c.PyType_AddWatcher "PyType_AddWatcher") will be called whenever
    [`PyType_Modified()`](#c.PyType_Modified "PyType_Modified") reports a change to *type*. (The callback may be
    called only once for a series of consecutive modifications to *type*, if
    `_PyType_Lookup()` is not called on *type* between the modifications;
    this is an implementation detail and subject to change.)

    An extension should never call `PyType_Watch` with a *watcher\_id* that was
    not returned to it by a previous call to [`PyType_AddWatcher()`](#c.PyType_AddWatcher "PyType_AddWatcher").

    Added in version 3.12.

int PyType\_Unwatch(int watcher\_id, [PyObject](structures.html#c.PyObject "PyObject") \*type)[Â¶](#c.PyType_Unwatch "Link to this definition")
:   Mark *type* as not watched. This undoes a previous call to
    [`PyType_Watch()`](#c.PyType_Watch "PyType_Watch"). *type* must not be `NULL`.

    An extension should never call this function with a *watcher\_id* that was
    not returned to it by a previous call to [`PyType_AddWatcher()`](#c.PyType_AddWatcher "PyType_AddWatcher").

    On success, this function returns `0`. On failure, this function returns
    `-1` with an exception set.

    Added in version 3.12.

typedef int (\*PyType\_WatchCallback)([PyObject](structures.html#c.PyObject "PyObject") \*type)[Â¶](#c.PyType_WatchCallback "Link to this definition")
:   Type of a type-watcher callback function.

    The callback must not modify *type* or cause [`PyType_Modified()`](#c.PyType_Modified "PyType_Modified") to be
    called on *type* or any type in its MRO; violating this rule could cause
    infinite recursion.

    Added in version 3.12.

int PyType\_HasFeature([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*o, int feature)[Â¶](#c.PyType_HasFeature "Link to this definition")
:   Return non-zero if the type object *o* sets the feature *feature*.
    Type features are denoted by single bit flags.

int PyType\_FastSubclass([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type, int flag)[Â¶](#c.PyType_FastSubclass "Link to this definition")
:   Return non-zero if the type object *type* sets the subclass flag *flag*.
    Subclass flags are denoted by
    [`Py_TPFLAGS_*_SUBCLASS`](typeobj.html#c.Py_TPFLAGS_LONG_SUBCLASS "Py_TPFLAGS_LONG_SUBCLASS").
    This function is used by many `_Check` functions for common types.

    See also

    [`PyObject_TypeCheck()`](object.html#c.PyObject_TypeCheck "PyObject_TypeCheck"), which is used as a slower alternative in
    `_Check` functions for types that donât come with subclass flags.

int PyType\_IS\_GC([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*o)[Â¶](#c.PyType_IS_GC "Link to this definition")
:   Return true if the type object includes support for the cycle detector; this
    tests the type flag [`Py_TPFLAGS_HAVE_GC`](typeobj.html#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC").

int PyType\_IsSubtype([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*a, [PyTypeObject](#c.PyTypeObject "PyTypeObject") \*b)[Â¶](#c.PyType_IsSubtype "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return true if *a* is a subtype of *b*.

    This function only checks for actual subtypes, which means that
    [`__subclasscheck__()`](../reference/datamodel.html#type.__subclasscheck__ "type.__subclasscheck__") is not called on *b*. Call
    [`PyObject_IsSubclass()`](object.html#c.PyObject_IsSubclass "PyObject_IsSubclass") to do the same check that [`issubclass()`](../library/functions.html#issubclass "issubclass")
    would do.

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_GenericAlloc([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") nitems)[Â¶](#c.PyType_GenericAlloc "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Generic handler for the [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") slot of a type
    object. Uses Pythonâs default memory allocation mechanism to allocate memory
    for a new instance, zeros the memory, then initializes the memory as if by
    calling [`PyObject_Init()`](allocation.html#c.PyObject_Init "PyObject_Init") or [`PyObject_InitVar()`](allocation.html#c.PyObject_InitVar "PyObject_InitVar").

    Do not call this directly to allocate memory for an object; call the typeâs
    [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") slot instead.

    For types that support garbage collection (i.e., the
    [`Py_TPFLAGS_HAVE_GC`](typeobj.html#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag is set), this function behaves like
    [`PyObject_GC_New`](gcsupport.html#c.PyObject_GC_New "PyObject_GC_New") or [`PyObject_GC_NewVar`](gcsupport.html#c.PyObject_GC_NewVar "PyObject_GC_NewVar") (except the
    memory is guaranteed to be zeroed before initialization), and should be
    paired with [`PyObject_GC_Del()`](gcsupport.html#c.PyObject_GC_Del "PyObject_GC_Del") in [`tp_free`](typeobj.html#c.PyTypeObject.tp_free "PyTypeObject.tp_free").
    Otherwise, it behaves like [`PyObject_New`](allocation.html#c.PyObject_New "PyObject_New") or
    [`PyObject_NewVar`](allocation.html#c.PyObject_NewVar "PyObject_NewVar") (except the memory is guaranteed to be zeroed
    before initialization) and should be paired with [`PyObject_Free()`](memory.html#c.PyObject_Free "PyObject_Free") in
    `tp_free`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_GenericNew([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type, [PyObject](structures.html#c.PyObject "PyObject") \*args, [PyObject](structures.html#c.PyObject "PyObject") \*kwds)[Â¶](#c.PyType_GenericNew "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Generic handler for the [`tp_new`](typeobj.html#c.PyTypeObject.tp_new "PyTypeObject.tp_new") slot of a type
    object. Creates a new instance using the typeâs
    [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") slot and returns the resulting object.

int PyType\_Ready([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyType_Ready "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Finalize a type object. This should be called on all type objects to finish
    their initialization. This function is responsible for adding inherited slots
    from a typeâs base class. Return `0` on success, or return `-1` and sets an
    exception on error.

    Note

    If some of the base classes implements the GC protocol and the provided
    type does not include the [`Py_TPFLAGS_HAVE_GC`](typeobj.html#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") in its flags, then
    the GC protocol will be automatically implemented from its parents. On
    the contrary, if the type being created does include
    `Py_TPFLAGS_HAVE_GC` in its flags then it **must** implement the
    GC protocol itself by at least implementing the
    [`tp_traverse`](typeobj.html#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") handle.

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_GetName([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyType_GetName "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Return the typeâs name. Equivalent to getting the typeâs
    [`__name__`](../reference/datamodel.html#type.__name__ "type.__name__") attribute.

    Added in version 3.11.

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_GetQualName([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyType_GetQualName "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.11.*

    Return the typeâs qualified name. Equivalent to getting the
    typeâs [`__qualname__`](../reference/datamodel.html#type.__qualname__ "type.__qualname__") attribute.

    Added in version 3.11.

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_GetFullyQualifiedName([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyType_GetFullyQualifiedName "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.13.*

    Return the typeâs fully qualified name. Equivalent to
    `f"{type.__module__}.{type.__qualname__}"`, or [`type.__qualname__`](../reference/datamodel.html#type.__qualname__ "type.__qualname__")
    if [`type.__module__`](../reference/datamodel.html#type.__module__ "type.__module__") is not a string or is equal to `"builtins"`.

    Added in version 3.13.

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_GetModuleName([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyType_GetModuleName "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.13.*

    Return the typeâs module name. Equivalent to getting the
    [`type.__module__`](../reference/datamodel.html#type.__module__ "type.__module__") attribute.

    Added in version 3.13.

void \*PyType\_GetSlot([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type, int slot)[Â¶](#c.PyType_GetSlot "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.4.*

    Return the function pointer stored in the given slot. If the
    result is `NULL`, this indicates that either the slot is `NULL`,
    or that the function was called with invalid parameters.
    Callers will typically cast the result pointer into the appropriate
    function type.

    See [`PyType_Slot.slot`](#c.PyType_Slot.slot "PyType_Slot.slot") for possible values of the *slot* argument.

    Added in version 3.4.

    Changed in version 3.10: [`PyType_GetSlot()`](#c.PyType_GetSlot "PyType_GetSlot") can now accept all types.
    Previously, it was limited to [heap types](typeobj.html#heap-types).

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_GetModule([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyType_GetModule "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Return the module object associated with the given type when the type was
    created using [`PyType_FromModuleAndSpec()`](#c.PyType_FromModuleAndSpec "PyType_FromModuleAndSpec").

    The returned reference is [borrowed](../glossary.html#term-borrowed-reference) from *type*,
    and will be valid as long as you hold a reference to *type*.
    Do not release it with [`Py_DECREF()`](refcounting.html#c.Py_DECREF "Py_DECREF") or similar.

    If no module is associated with the given type, sets [`TypeError`](../library/exceptions.html#TypeError "TypeError")
    and returns `NULL`.

    This function is usually used to get the module in which a method is defined.
    Note that in such a method, `PyType_GetModule(Py_TYPE(self))`
    may not return the intended result.
    `Py_TYPE(self)` may be a *subclass* of the intended class, and subclasses
    are not necessarily defined in the same module as their superclass.
    See [`PyCMethod`](structures.html#c.PyCMethod "PyCMethod") to get the class that defines the method.
    See [`PyType_GetModuleByDef()`](#c.PyType_GetModuleByDef "PyType_GetModuleByDef") for cases when `PyCMethod` cannot
    be used.

    Added in version 3.9.

void \*PyType\_GetModuleState([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyType_GetModuleState "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Return the state of the module object associated with the given type.
    This is a shortcut for calling [`PyModule_GetState()`](module.html#c.PyModule_GetState "PyModule_GetState") on the result
    of [`PyType_GetModule()`](#c.PyType_GetModule "PyType_GetModule").

    If no module is associated with the given type, sets [`TypeError`](../library/exceptions.html#TypeError "TypeError")
    and returns `NULL`.

    If the *type* has an associated module but its state is `NULL`,
    returns `NULL` without setting an exception.

    Added in version 3.9.

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_GetModuleByDef([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type, struct [PyModuleDef](module.html#c.PyModuleDef "PyModuleDef") \*def)[Â¶](#c.PyType_GetModuleByDef "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.13.*

    Find the first superclass whose module was created from
    the given [`PyModuleDef`](module.html#c.PyModuleDef "PyModuleDef") *def*, and return that module.

    If no module is found, raises a [`TypeError`](../library/exceptions.html#TypeError "TypeError") and returns `NULL`.

    This function is intended to be used together with
    [`PyModule_GetState()`](module.html#c.PyModule_GetState "PyModule_GetState") to get module state from slot methods (such as
    [`tp_init`](typeobj.html#c.PyTypeObject.tp_init "PyTypeObject.tp_init") or [`nb_add`](typeobj.html#c.PyNumberMethods.nb_add "PyNumberMethods.nb_add"))
    and other places where a methodâs defining class cannot be passed using the
    [`PyCMethod`](structures.html#c.PyCMethod "PyCMethod") calling convention.

    The returned reference is [borrowed](../glossary.html#term-borrowed-reference) from *type*,
    and will be valid as long as you hold a reference to *type*.
    Do not release it with [`Py_DECREF()`](refcounting.html#c.Py_DECREF "Py_DECREF") or similar.

    Added in version 3.11.

int PyType\_GetBaseByToken([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type, void \*token, [PyTypeObject](#c.PyTypeObject "PyTypeObject") \*\*result)[Â¶](#c.PyType_GetBaseByToken "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.14.*

    Find the first superclass in *type*âs [method resolution order](../glossary.html#term-method-resolution-order) whose
    [`Py_tp_token`](#c.Py_tp_token "Py_tp_token") token is equal to the given one.

    * If found, set *\*result* to a new [strong reference](../glossary.html#term-strong-reference)
      to it and return `1`.
    * If not found, set *\*result* to `NULL` and return `0`.
    * On error, set *\*result* to `NULL` and return `-1` with an
      exception set.

    The *result* argument may be `NULL`, in which case *\*result* is not set.
    Use this if you need only the return value.

    The *token* argument may not be `NULL`.

    Added in version 3.14.

int PyUnstable\_Type\_AssignVersionTag([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyUnstable_Type_AssignVersionTag "Link to this definition")
:   *This is [Unstable API](stable.html#unstable-c-api). It may change without warning in minor releases.*

    Attempt to assign a version tag to the given type.

    Returns 1 if the type already had a valid version tag or a new one was
    assigned, or 0 if a new tag could not be assigned.

    Added in version 3.12.

int PyType\_SUPPORTS\_WEAKREFS([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyType_SUPPORTS_WEAKREFS "Link to this definition")
:   Return true if instances of *type* support creating weak references, false
    otherwise. This function always succeeds. *type* must not be `NULL`.

    See also

    * [Weak Reference Objects](weakref.html#weakrefobjects)
    * [`weakref`](../library/weakref.html#module-weakref "weakref: Support for weak references and weak dictionaries.")

## Creating Heap-Allocated Types[Â¶](#creating-heap-allocated-types "Link to this heading")

The following functions and structs are used to create
[heap types](typeobj.html#heap-types).

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_FromMetaclass([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*metaclass, [PyObject](structures.html#c.PyObject "PyObject") \*module, [PyType\_Spec](#c.PyType_Spec "PyType_Spec") \*spec, [PyObject](structures.html#c.PyObject "PyObject") \*bases)[Â¶](#c.PyType_FromMetaclass "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.12.*

    Create and return a [heap type](typeobj.html#heap-types) from the *spec*
    (see [`Py_TPFLAGS_HEAPTYPE`](typeobj.html#c.Py_TPFLAGS_HEAPTYPE "Py_TPFLAGS_HEAPTYPE")).

    The metaclass *metaclass* is used to construct the resulting type object.
    When *metaclass* is `NULL`, the metaclass is derived from *bases*
    (or *Py\_tp\_base[s]* slots if *bases* is `NULL`, see below).

    Metaclasses that override [`tp_new`](typeobj.html#c.PyTypeObject.tp_new "PyTypeObject.tp_new") are not
    supported, except if `tp_new` is `NULL`.

    The *bases* argument can be used to specify base classes; it can either
    be only one class or a tuple of classes.
    If *bases* is `NULL`, the [`Py_tp_bases`](typeobj.html#c.Py_tp_bases "Py_tp_bases") slot is used instead.
    If that also is `NULL`, the [`Py_tp_base`](typeobj.html#c.Py_tp_base "Py_tp_base") slot is used instead.
    If that also is `NULL`, the new type derives from [`object`](../library/functions.html#object "object").

    The *module* argument can be used to record the module in which the new
    class is defined. It must be a module object or `NULL`.
    If not `NULL`, the module is associated with the new type and can later be
    retrieved with [`PyType_GetModule()`](#c.PyType_GetModule "PyType_GetModule").
    The associated module is not inherited by subclasses; it must be specified
    for each class individually.

    This function calls [`PyType_Ready()`](#c.PyType_Ready "PyType_Ready") on the new type.

    Note that this function does *not* fully match the behavior of
    calling [`type()`](../library/functions.html#type "type") or using the [`class`](../reference/compound_stmts.html#class) statement.
    With user-provided base types or metaclasses, prefer
    [calling](call.html#capi-call) `type` (or the metaclass)
    over `PyType_From*` functions.
    Specifically:

    * [`__new__()`](../reference/datamodel.html#object.__new__ "object.__new__") is not called on the new class
      (and it must be set to `type.__new__`).
    * [`__init__()`](../reference/datamodel.html#object.__init__ "object.__init__") is not called on the new class.
    * [`__init_subclass__()`](../reference/datamodel.html#object.__init_subclass__ "object.__init_subclass__") is not called on any bases.
    * [`__set_name__()`](../reference/datamodel.html#object.__set_name__ "object.__set_name__") is not called on new descriptors.

    Added in version 3.12.

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_FromModuleAndSpec([PyObject](structures.html#c.PyObject "PyObject") \*module, [PyType\_Spec](#c.PyType_Spec "PyType_Spec") \*spec, [PyObject](structures.html#c.PyObject "PyObject") \*bases)[Â¶](#c.PyType_FromModuleAndSpec "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Equivalent to `PyType_FromMetaclass(NULL, module, spec, bases)`.

    Added in version 3.9.

    Changed in version 3.10: The function now accepts a single class as the *bases* argument and
    `NULL` as the `tp_doc` slot.

    Changed in version 3.12: The function now finds and uses a metaclass corresponding to the provided
    base classes. Previously, only [`type`](../library/functions.html#type "type") instances were returned.

    The [`tp_new`](typeobj.html#c.PyTypeObject.tp_new "PyTypeObject.tp_new") of the metaclass is *ignored*.
    which may result in incomplete initialization.
    Creating classes whose metaclass overrides
    `tp_new` is deprecated.

    Changed in version 3.14: Creating classes whose metaclass overrides
    [`tp_new`](typeobj.html#c.PyTypeObject.tp_new "PyTypeObject.tp_new") is no longer allowed.

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_FromSpecWithBases([PyType\_Spec](#c.PyType_Spec "PyType_Spec") \*spec, [PyObject](structures.html#c.PyObject "PyObject") \*bases)[Â¶](#c.PyType_FromSpecWithBases "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.3.*

    Equivalent to `PyType_FromMetaclass(NULL, NULL, spec, bases)`.

    Added in version 3.3.

    Changed in version 3.12: The function now finds and uses a metaclass corresponding to the provided
    base classes. Previously, only [`type`](../library/functions.html#type "type") instances were returned.

    The [`tp_new`](typeobj.html#c.PyTypeObject.tp_new "PyTypeObject.tp_new") of the metaclass is *ignored*.
    which may result in incomplete initialization.
    Creating classes whose metaclass overrides
    `tp_new` is deprecated.

    Changed in version 3.14: Creating classes whose metaclass overrides
    [`tp_new`](typeobj.html#c.PyTypeObject.tp_new "PyTypeObject.tp_new") is no longer allowed.

[PyObject](structures.html#c.PyObject "PyObject") \*PyType\_FromSpec([PyType\_Spec](#c.PyType_Spec "PyType_Spec") \*spec)[Â¶](#c.PyType_FromSpec "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Equivalent to `PyType_FromMetaclass(NULL, NULL, spec, NULL)`.

    Changed in version 3.12: The function now finds and uses a metaclass corresponding to the
    base classes provided in *Py\_tp\_base[s]* slots.
    Previously, only [`type`](../library/functions.html#type "type") instances were returned.

    The [`tp_new`](typeobj.html#c.PyTypeObject.tp_new "PyTypeObject.tp_new") of the metaclass is *ignored*.
    which may result in incomplete initialization.
    Creating classes whose metaclass overrides
    `tp_new` is deprecated.

    Changed in version 3.14: Creating classes whose metaclass overrides
    [`tp_new`](typeobj.html#c.PyTypeObject.tp_new "PyTypeObject.tp_new") is no longer allowed.

int PyType\_Freeze([PyTypeObject](#c.PyTypeObject "PyTypeObject") \*type)[Â¶](#c.PyType_Freeze "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.14.*

    Make a type immutable: set the [`Py_TPFLAGS_IMMUTABLETYPE`](typeobj.html#c.Py_TPFLAGS_IMMUTABLETYPE "Py_TPFLAGS_IMMUTABLETYPE") flag.

    All base classes of *type* must be immutable.

    On success, return `0`.
    On error, set an exception and return `-1`.

    The type must not be used before itâs made immutable. For example, type
    instances must not be created before the type is made immutable.

    Added in version 3.14.







type PyType\_Spec[Â¶](#c.PyType_Spec "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) (including all members).*

    Structure defining a typeâs behavior.

    const char \*name[Â¶](#c.PyType_Spec.name "Link to this definition")
    :   Name of the type, used to set [`PyTypeObject.tp_name`](typeobj.html#c.PyTypeObject.tp_name "PyTypeObject.tp_name").

    int basicsize[Â¶](#c.PyType_Spec.basicsize "Link to this definition")
    :   If positive, specifies the size of the instance in bytes.
        It is used to set [`PyTypeObject.tp_basicsize`](typeobj.html#c.PyTypeObject.tp_basicsize "PyTypeObject.tp_basicsize").

        If zero, specifies that [`tp_basicsize`](typeobj.html#c.PyTypeObject.tp_basicsize "PyTypeObject.tp_basicsize")
        should be inherited.

        If negative, the absolute value specifies how much space instances of the
        class need *in addition* to the superclass.
        Use [`PyObject_GetTypeData()`](object.html#c.PyObject_GetTypeData "PyObject_GetTypeData") to get a pointer to subclass-specific
        memory reserved this way.
        For negative `basicsize`, Python will insert padding when
        needed to meet [`tp_basicsize`](typeobj.html#c.PyTypeObject.tp_basicsize "PyTypeObject.tp_basicsize")âs alignment
        requirements.

        Changed in version 3.12: Previously, this field could not be negative.

    int itemsize[Â¶](#c.PyType_Spec.itemsize "Link to this definition")
    :   Size of one element of a variable-size type, in bytes.
        Used to set [`PyTypeObject.tp_itemsize`](typeobj.html#c.PyTypeObject.tp_itemsize "PyTypeObject.tp_itemsize").
        See `tp_itemsize` documentation for caveats.

        If zero, [`tp_itemsize`](typeobj.html#c.PyTypeObject.tp_itemsize "PyTypeObject.tp_itemsize") is inherited.
        Extending arbitrary variable-sized classes is dangerous,
        since some types use a fixed offset for variable-sized memory,
        which can then overlap fixed-sized memory used by a subclass.
        To help prevent mistakes, inheriting `itemsize` is only possible
        in the following situations:

        * The base is not variable-sized (its
          [`tp_itemsize`](typeobj.html#c.PyTypeObject.tp_itemsize "PyTypeObject.tp_itemsize")).
        * The requested [`PyType_Spec.basicsize`](#c.PyType_Spec.basicsize "PyType_Spec.basicsize") is positive,
          suggesting that the memory layout of the base class is known.
        * The requested [`PyType_Spec.basicsize`](#c.PyType_Spec.basicsize "PyType_Spec.basicsize") is zero,
          suggesting that the subclass does not access the instanceâs memory
          directly.
        * With the [`Py_TPFLAGS_ITEMS_AT_END`](typeobj.html#c.Py_TPFLAGS_ITEMS_AT_END "Py_TPFLAGS_ITEMS_AT_END") flag.

    unsigned int flags[Â¶](#c.PyType_Spec.flags "Link to this definition")
    :   Type flags, used to set [`PyTypeObject.tp_flags`](typeobj.html#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags").

        If the `Py_TPFLAGS_HEAPTYPE` flag is not set,
        [`PyType_FromSpecWithBases()`](#c.PyType_FromSpecWithBases "PyType_FromSpecWithBases") sets it automatically.

    [PyType\_Slot](#c.PyType_Slot "PyType_Slot") \*slots[Â¶](#c.PyType_Spec.slots "Link to this definition")
    :   Array of [`PyType_Slot`](#c.PyType_Slot "PyType_Slot") structures.
        Terminated by the special slot value `{0, NULL}`.

        Each slot ID should be specified at most once.




type PyType\_Slot[Â¶](#c.PyType_Slot "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) (including all members).*

    Structure defining optional functionality of a type, containing a slot ID
    and a value pointer.

    int slot[Â¶](#c.PyType_Slot.slot "Link to this definition")
    :   A slot ID.

        Slot IDs are named like the field names of the structures
        [`PyTypeObject`](#c.PyTypeObject "PyTypeObject"), [`PyNumberMethods`](typeobj.html#c.PyNumberMethods "PyNumberMethods"),
        [`PySequenceMethods`](typeobj.html#c.PySequenceMethods "PySequenceMethods"), [`PyMappingMethods`](typeobj.html#c.PyMappingMethods "PyMappingMethods") and
        [`PyAsyncMethods`](typeobj.html#c.PyAsyncMethods "PyAsyncMethods") with an added `Py_` prefix.
        For example, use:

        * [`Py_tp_dealloc`](typeobj.html#c.Py_tp_dealloc "Py_tp_dealloc") to set [`PyTypeObject.tp_dealloc`](typeobj.html#c.PyTypeObject.tp_dealloc "PyTypeObject.tp_dealloc")
        * [`Py_nb_add`](typeobj.html#c.Py_nb_add "Py_nb_add") to set [`PyNumberMethods.nb_add`](typeobj.html#c.PyNumberMethods.nb_add "PyNumberMethods.nb_add")
        * [`Py_sq_length`](typeobj.html#c.Py_sq_length "Py_sq_length") to set [`PySequenceMethods.sq_length`](typeobj.html#c.PySequenceMethods.sq_length "PySequenceMethods.sq_length")

        An additional slot is supported that does not correspond to a
        `PyTypeObject` struct field:

        * [`Py_tp_token`](#c.Py_tp_token "Py_tp_token")

        The following âoffsetâ fields cannot be set using [`PyType_Slot`](#c.PyType_Slot "PyType_Slot"):

        * [`tp_weaklistoffset`](typeobj.html#c.PyTypeObject.tp_weaklistoffset "PyTypeObject.tp_weaklistoffset")
          (use [`Py_TPFLAGS_MANAGED_WEAKREF`](typeobj.html#c.Py_TPFLAGS_MANAGED_WEAKREF "Py_TPFLAGS_MANAGED_WEAKREF") instead if possible)
        * [`tp_dictoffset`](typeobj.html#c.PyTypeObject.tp_dictoffset "PyTypeObject.tp_dictoffset")
          (use [`Py_TPFLAGS_MANAGED_DICT`](typeobj.html#c.Py_TPFLAGS_MANAGED_DICT "Py_TPFLAGS_MANAGED_DICT") instead if possible)
        * [`tp_vectorcall_offset`](typeobj.html#c.PyTypeObject.tp_vectorcall_offset "PyTypeObject.tp_vectorcall_offset")
          (use `"__vectorcalloffset__"` in
          [PyMemberDef](structures.html#pymemberdef-offsets))

        If it is not possible to switch to a `MANAGED` flag (for example,
        for vectorcall or to support Python older than 3.12), specify the
        offset in [`Py_tp_members`](typeobj.html#c.Py_tp_members "Py_tp_members").
        See [PyMemberDef documentation](structures.html#pymemberdef-offsets)
        for details.

        The following internal fields cannot be set at all when creating a heap
        type:

        * [`tp_dict`](typeobj.html#c.PyTypeObject.tp_dict "PyTypeObject.tp_dict"),
          [`tp_mro`](typeobj.html#c.PyTypeObject.tp_mro "PyTypeObject.tp_mro"),
          [`tp_cache`](typeobj.html#c.PyTypeObject.tp_cache "PyTypeObject.tp_cache"),
          [`tp_subclasses`](typeobj.html#c.PyTypeObject.tp_subclasses "PyTypeObject.tp_subclasses"), and
          [`tp_weaklist`](typeobj.html#c.PyTypeObject.tp_weaklist "PyTypeObject.tp_weaklist").

        Setting [`Py_tp_bases`](typeobj.html#c.Py_tp_bases "Py_tp_bases") or [`Py_tp_base`](typeobj.html#c.Py_tp_base "Py_tp_base") may be
        problematic on some platforms.
        To avoid issues, use the *bases* argument of
        [`PyType_FromSpecWithBases()`](#c.PyType_FromSpecWithBases "PyType_FromSpecWithBases") instead.

        Changed in version 3.9: Slots in [`PyBufferProcs`](typeobj.html#c.PyBufferProcs "PyBufferProcs") may be set in the unlimited API.

        Changed in version 3.11: [`bf_getbuffer`](typeobj.html#c.PyBufferProcs.bf_getbuffer "PyBufferProcs.bf_getbuffer") and
        [`bf_releasebuffer`](typeobj.html#c.PyBufferProcs.bf_releasebuffer "PyBufferProcs.bf_releasebuffer") are now available
        under the [limited API](stable.html#limited-c-api).

        Changed in version 3.14: The field [`tp_vectorcall`](typeobj.html#c.PyTypeObject.tp_vectorcall "PyTypeObject.tp_vectorcall") can now be set
        using [`Py_tp_vectorcall`](typeobj.html#c.Py_tp_vectorcall "Py_tp_vectorcall"). See the fieldâs documentation
        for details.

    void \*pfunc[Â¶](#c.PyType_Slot.pfunc "Link to this definition")
    :   The desired value of the slot. In most cases, this is a pointer
        to a function.

        *pfunc* values may not be `NULL`, except for the following slots:

        * [`Py_tp_doc`](typeobj.html#c.Py_tp_doc "Py_tp_doc")
        * [`Py_tp_token`](#c.Py_tp_token "Py_tp_token") (for clarity, prefer [`Py_TP_USE_SPEC`](#c.Py_TP_USE_SPEC "Py_TP_USE_SPEC")
          rather than `NULL`)

Py\_tp\_token[Â¶](#c.Py_tp_token "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.14.*

    A [`slot`](#c.PyType_Slot.slot "PyType_Slot.slot") that records a static memory layout ID
    for a class.

    If the [`PyType_Spec`](#c.PyType_Spec "PyType_Spec") of the class is statically
    allocated, the token can be set to the spec using the special value
    [`Py_TP_USE_SPEC`](#c.Py_TP_USE_SPEC "Py_TP_USE_SPEC"):

    ```
    static PyType_Slot foo_slots[] = {
       {Py_tp_token, Py_TP_USE_SPEC},
    ```

    It can also be set to an arbitrary pointer, but you must ensure that:

    * The pointer outlives the class, so itâs not reused for something else
      while the class exists.
    * It âbelongsâ to the extension module where the class lives, so it will not
      clash with other extensions.

    Use [`PyType_GetBaseByToken()`](#c.PyType_GetBaseByToken "PyType_GetBaseByToken") to check if a classâs superclass has
    a given token â that is, check whether the memory layout is compatible.

    To get the token for a given class (without considering superclasses),
    use [`PyType_GetSlot()`](#c.PyType_GetSlot "PyType_GetSlot") with `Py_tp_token`.

    Added in version 3.14.

    Py\_TP\_USE\_SPEC[Â¶](#c.Py_TP_USE_SPEC "Link to this definition")
    :   *Part of the [Stable ABI](stable.html#stable) since version 3.14.*

        Used as a value with [`Py_tp_token`](#c.Py_tp_token "Py_tp_token") to set the token to the
        classâs [`PyType_Spec`](#c.PyType_Spec "PyType_Spec").
        Expands to `NULL`.

        Added in version 3.14.
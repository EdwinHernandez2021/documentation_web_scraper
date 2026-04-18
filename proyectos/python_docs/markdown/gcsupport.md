# Supporting Cyclic Garbage Collection[Â¶](#supporting-cyclic-garbage-collection "Link to this heading")

Pythonâs support for detecting and collecting garbage which involves circular
references requires support from object types which are âcontainersâ for other
objects which may also be containers. Types which do not store references to
other objects, or which only store references to atomic types (such as numbers
or strings), do not need to provide any explicit support for garbage
collection.

To create a container type, the [`tp_flags`](typeobj.html#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags") field of the type object must
include the [`Py_TPFLAGS_HAVE_GC`](typeobj.html#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") and provide an implementation of the
[`tp_traverse`](typeobj.html#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") handler. If instances of the type are mutable, a
[`tp_clear`](typeobj.html#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear") implementation must also be provided.

[`Py_TPFLAGS_HAVE_GC`](typeobj.html#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC")
:   Objects with a type with this flag set must conform with the rules
    documented here. For convenience these objects will be referred to as
    container objects.

Constructors for container types must conform to two rules:

1. The memory for the object must be allocated using [`PyObject_GC_New`](#c.PyObject_GC_New "PyObject_GC_New")
   or [`PyObject_GC_NewVar`](#c.PyObject_GC_NewVar "PyObject_GC_NewVar").
2. Once all the fields which may contain references to other containers are
   initialized, it must call [`PyObject_GC_Track()`](#c.PyObject_GC_Track "PyObject_GC_Track").

Similarly, the deallocator for the object must conform to a similar pair of
rules:

1. Before fields which refer to other containers are invalidated,
   [`PyObject_GC_UnTrack()`](#c.PyObject_GC_UnTrack "PyObject_GC_UnTrack") must be called.
2. The objectâs memory must be deallocated using [`PyObject_GC_Del()`](#c.PyObject_GC_Del "PyObject_GC_Del").

   Warning

   If a type adds the Py\_TPFLAGS\_HAVE\_GC, then it *must* implement at least
   a [`tp_traverse`](typeobj.html#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") handler or explicitly use one
   from its subclass or subclasses.

   When calling [`PyType_Ready()`](type.html#c.PyType_Ready "PyType_Ready") or some of the APIs that indirectly
   call it like [`PyType_FromSpecWithBases()`](type.html#c.PyType_FromSpecWithBases "PyType_FromSpecWithBases") or
   [`PyType_FromSpec()`](type.html#c.PyType_FromSpec "PyType_FromSpec") the interpreter will automatically populate the
   [`tp_flags`](typeobj.html#c.PyTypeObject.tp_flags "PyTypeObject.tp_flags"), [`tp_traverse`](typeobj.html#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse")
   and [`tp_clear`](typeobj.html#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear") fields if the type inherits from a
   class that implements the garbage collector protocol and the child class
   does *not* include the [`Py_TPFLAGS_HAVE_GC`](typeobj.html#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag.

PyObject\_GC\_New(TYPE, typeobj)[Â¶](#c.PyObject_GC_New "Link to this definition")
:   Analogous to [`PyObject_New`](allocation.html#c.PyObject_New "PyObject_New") but for container objects with the
    [`Py_TPFLAGS_HAVE_GC`](typeobj.html#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag set.

    Do not call this directly to allocate memory for an object; call the typeâs
    [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") slot instead.

    When populating a typeâs [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") slot,
    [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc") is preferred over a custom function that
    simply calls this macro.

    Memory allocated by this macro must be freed with
    [`PyObject_GC_Del()`](#c.PyObject_GC_Del "PyObject_GC_Del") (usually called via the objectâs
    [`tp_free`](typeobj.html#c.PyTypeObject.tp_free "PyTypeObject.tp_free") slot).

    See also

    * [`PyObject_GC_Del()`](#c.PyObject_GC_Del "PyObject_GC_Del")
    * [`PyObject_New`](allocation.html#c.PyObject_New "PyObject_New")
    * [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc")
    * [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc")

PyObject\_GC\_NewVar(TYPE, typeobj, size)[Â¶](#c.PyObject_GC_NewVar "Link to this definition")
:   Analogous to [`PyObject_NewVar`](allocation.html#c.PyObject_NewVar "PyObject_NewVar") but for container objects with the
    [`Py_TPFLAGS_HAVE_GC`](typeobj.html#c.Py_TPFLAGS_HAVE_GC "Py_TPFLAGS_HAVE_GC") flag set.

    Do not call this directly to allocate memory for an object; call the typeâs
    [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") slot instead.

    When populating a typeâs [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc") slot,
    [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc") is preferred over a custom function that
    simply calls this macro.

    Memory allocated by this macro must be freed with
    [`PyObject_GC_Del()`](#c.PyObject_GC_Del "PyObject_GC_Del") (usually called via the objectâs
    [`tp_free`](typeobj.html#c.PyTypeObject.tp_free "PyTypeObject.tp_free") slot).

    See also

    * [`PyObject_GC_Del()`](#c.PyObject_GC_Del "PyObject_GC_Del")
    * [`PyObject_NewVar`](allocation.html#c.PyObject_NewVar "PyObject_NewVar")
    * [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc")
    * [`tp_alloc`](typeobj.html#c.PyTypeObject.tp_alloc "PyTypeObject.tp_alloc")

[PyObject](structures.html#c.PyObject "PyObject") \*PyUnstable\_Object\_GC\_NewWithExtraData([PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") \*type, size\_t extra\_size)[Â¶](#c.PyUnstable_Object_GC_NewWithExtraData "Link to this definition")
:   *This is [Unstable API](stable.html#unstable-c-api). It may change without warning in minor releases.*

    Analogous to [`PyObject_GC_New`](#c.PyObject_GC_New "PyObject_GC_New") but allocates *extra\_size*
    bytes at the end of the object (at offset
    [`tp_basicsize`](typeobj.html#c.PyTypeObject.tp_basicsize "PyTypeObject.tp_basicsize")).
    The allocated memory is initialized to zeros,
    except for the [`Python object header`](structures.html#c.PyObject "PyObject").

    The extra data will be deallocated with the object, but otherwise it is
    not managed by Python.

    Memory allocated by this function must be freed with
    [`PyObject_GC_Del()`](#c.PyObject_GC_Del "PyObject_GC_Del") (usually called via the objectâs
    [`tp_free`](typeobj.html#c.PyTypeObject.tp_free "PyTypeObject.tp_free") slot).

    Warning

    The function is marked as unstable because the final mechanism
    for reserving extra data after an instance is not yet decided.
    For allocating a variable number of fields, prefer using
    [`PyVarObject`](structures.html#c.PyVarObject "PyVarObject") and [`tp_itemsize`](typeobj.html#c.PyTypeObject.tp_itemsize "PyTypeObject.tp_itemsize")
    instead.

    Added in version 3.12.

PyObject\_GC\_Resize(TYPE, op, newsize)[Â¶](#c.PyObject_GC_Resize "Link to this definition")
:   Resize an object allocated by [`PyObject_NewVar`](allocation.html#c.PyObject_NewVar "PyObject_NewVar").
    Returns the resized object of type `TYPE*` (refers to any C type)
    or `NULL` on failure.

    *op* must be of type [PyVarObject](structures.html#c.PyVarObject "PyVarObject")\*
    and must not be tracked by the collector yet.
    *newsize* must be of type [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t").

void PyObject\_GC\_Track([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyObject_GC_Track "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Adds the object *op* to the set of container objects tracked by the
    collector. The collector can run at unexpected times so objects must be
    valid while being tracked. This should be called once all the fields
    followed by the [`tp_traverse`](typeobj.html#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") handler become valid, usually near the
    end of the constructor.

int PyObject\_IS\_GC([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyObject_IS_GC "Link to this definition")
:   Returns non-zero if the object implements the garbage collector protocol,
    otherwise returns 0.

    The object cannot be tracked by the garbage collector if this function returns 0.

int PyObject\_GC\_IsTracked([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyObject_GC_IsTracked "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.9.*

    Returns 1 if the object type of *op* implements the GC protocol and *op* is being
    currently tracked by the garbage collector and 0 otherwise.

    This is analogous to the Python function [`gc.is_tracked()`](../library/gc.html#gc.is_tracked "gc.is_tracked").

    Added in version 3.9.

int PyObject\_GC\_IsFinalized([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyObject_GC_IsFinalized "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.9.*

    Returns 1 if the object type of *op* implements the GC protocol and *op* has been
    already finalized by the garbage collector and 0 otherwise.

    This is analogous to the Python function [`gc.is_finalized()`](../library/gc.html#gc.is_finalized "gc.is_finalized").

    Added in version 3.9.

void PyObject\_GC\_Del(void \*op)[Â¶](#c.PyObject_GC_Del "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Releases memory allocated to an object using [`PyObject_GC_New`](#c.PyObject_GC_New "PyObject_GC_New") or
    [`PyObject_GC_NewVar`](#c.PyObject_GC_NewVar "PyObject_GC_NewVar").

    Do not call this directly to free an objectâs memory; call the typeâs
    [`tp_free`](typeobj.html#c.PyTypeObject.tp_free "PyTypeObject.tp_free") slot instead.

    Do not use this for memory allocated by [`PyObject_New`](allocation.html#c.PyObject_New "PyObject_New"),
    [`PyObject_NewVar`](allocation.html#c.PyObject_NewVar "PyObject_NewVar"), or related allocation functions; use
    [`PyObject_Free()`](memory.html#c.PyObject_Free "PyObject_Free") instead.

    See also

    * [`PyObject_Free()`](memory.html#c.PyObject_Free "PyObject_Free") is the non-GC equivalent of this function.
    * [`PyObject_GC_New`](#c.PyObject_GC_New "PyObject_GC_New")
    * [`PyObject_GC_NewVar`](#c.PyObject_GC_NewVar "PyObject_GC_NewVar")
    * [`PyType_GenericAlloc()`](type.html#c.PyType_GenericAlloc "PyType_GenericAlloc")
    * [`tp_free`](typeobj.html#c.PyTypeObject.tp_free "PyTypeObject.tp_free")

void PyObject\_GC\_UnTrack(void \*op)[Â¶](#c.PyObject_GC_UnTrack "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Remove the object *op* from the set of container objects tracked by the
    collector. Note that [`PyObject_GC_Track()`](#c.PyObject_GC_Track "PyObject_GC_Track") can be called again on
    this object to add it back to the set of tracked objects. The deallocator
    ([`tp_dealloc`](typeobj.html#c.PyTypeObject.tp_dealloc "PyTypeObject.tp_dealloc") handler) should call this for the object before any of
    the fields used by the [`tp_traverse`](typeobj.html#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") handler become invalid.

Changed in version 3.8: The `_PyObject_GC_TRACK()` and `_PyObject_GC_UNTRACK()` macros
have been removed from the public C API.

The [`tp_traverse`](typeobj.html#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") handler accepts a function parameter of this type:

typedef int (\*visitproc)([PyObject](structures.html#c.PyObject "PyObject") \*object, void \*arg)[Â¶](#c.visitproc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Type of the visitor function passed to the [`tp_traverse`](typeobj.html#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") handler.
    The function should be called with an object to traverse as *object* and
    the third parameter to the `tp_traverse` handler as *arg*. The
    Python core uses several visitor functions to implement cyclic garbage
    detection; itâs not expected that users will need to write their own
    visitor functions.

The [`tp_traverse`](typeobj.html#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") handler must have the following type:

typedef int (\*traverseproc)([PyObject](structures.html#c.PyObject "PyObject") \*self, [visitproc](#c.visitproc "visitproc") visit, void \*arg)[Â¶](#c.traverseproc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Traversal function for a container object. Implementations must call the
    *visit* function for each object directly contained by *self*, with the
    parameters to *visit* being the contained object and the *arg* value passed
    to the handler. The *visit* function must not be called with a `NULL`
    object argument. If *visit* returns a non-zero value that value should be
    returned immediately.

    The traversal function must not have any side effects. Implementations
    may not modify the reference counts of any Python objects nor create or
    destroy any Python objects.

To simplify writing [`tp_traverse`](typeobj.html#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") handlers, a [`Py_VISIT()`](#c.Py_VISIT "Py_VISIT") macro is
provided. In order to use this macro, the `tp_traverse` implementation
must name its arguments exactly *visit* and *arg*:

Py\_VISIT(o)[Â¶](#c.Py_VISIT "Link to this definition")
:   If the [PyObject](structures.html#c.PyObject "PyObject")\* *o* is not `NULL`, call the *visit* callback, with arguments *o*
    and *arg*. If *visit* returns a non-zero value, then return it.
    Using this macro, [`tp_traverse`](typeobj.html#c.PyTypeObject.tp_traverse "PyTypeObject.tp_traverse") handlers
    look like:

    ```
    static int
    my_traverse(Noddy *self, visitproc visit, void *arg)
    {
        Py_VISIT(self->foo);
        Py_VISIT(self->bar);
        return 0;
    }
    ```

The [`tp_clear`](typeobj.html#c.PyTypeObject.tp_clear "PyTypeObject.tp_clear") handler must be of the [`inquiry`](#c.inquiry "inquiry") type, or `NULL`
if the object is immutable.

typedef int (\*inquiry)([PyObject](structures.html#c.PyObject "PyObject") \*self)[Â¶](#c.inquiry "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Drop references that may have created reference cycles. Immutable objects
    do not have to define this method since they can never directly create
    reference cycles. Note that the object must still be valid after calling
    this method (donât just call [`Py_DECREF()`](refcounting.html#c.Py_DECREF "Py_DECREF") on a reference). The
    collector will call this method if it detects that this object is involved
    in a reference cycle.

## Controlling the Garbage Collector State[Â¶](#controlling-the-garbage-collector-state "Link to this heading")

The C-API provides the following functions for controlling
garbage collection runs.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyGC\_Collect(void)[Â¶](#c.PyGC_Collect "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Perform a full garbage collection, if the garbage collector is enabled.
    (Note that [`gc.collect()`](../library/gc.html#gc.collect "gc.collect") runs it unconditionally.)

    Returns the number of collected + unreachable objects which cannot
    be collected.
    If the garbage collector is disabled or already collecting,
    returns `0` immediately.
    Errors during garbage collection are passed to [`sys.unraisablehook`](../library/sys.html#sys.unraisablehook "sys.unraisablehook").
    This function does not raise exceptions.

int PyGC\_Enable(void)[Â¶](#c.PyGC_Enable "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Enable the garbage collector: similar to [`gc.enable()`](../library/gc.html#gc.enable "gc.enable").
    Returns the previous state, 0 for disabled and 1 for enabled.

    Added in version 3.10.

int PyGC\_Disable(void)[Â¶](#c.PyGC_Disable "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Disable the garbage collector: similar to [`gc.disable()`](../library/gc.html#gc.disable "gc.disable").
    Returns the previous state, 0 for disabled and 1 for enabled.

    Added in version 3.10.

int PyGC\_IsEnabled(void)[Â¶](#c.PyGC_IsEnabled "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Query the state of the garbage collector: similar to [`gc.isenabled()`](../library/gc.html#gc.isenabled "gc.isenabled").
    Returns the current state, 0 for disabled and 1 for enabled.

    Added in version 3.10.

## Querying Garbage Collector State[Â¶](#querying-garbage-collector-state "Link to this heading")

The C-API provides the following interface for querying information about
the garbage collector.

void PyUnstable\_GC\_VisitObjects([gcvisitobjects\_t](#c.gcvisitobjects_t "gcvisitobjects_t") callback, void \*arg)[Â¶](#c.PyUnstable_GC_VisitObjects "Link to this definition")
:   *This is [Unstable API](stable.html#unstable-c-api). It may change without warning in minor releases.*

    Run supplied *callback* on all live GC-capable objects. *arg* is passed through to
    all invocations of *callback*.

    Warning

    If new objects are (de)allocated by the callback it is undefined if they
    will be visited.

    Garbage collection is disabled during operation. Explicitly running a collection
    in the callback may lead to undefined behaviour e.g. visiting the same objects
    multiple times or not at all.

    Added in version 3.12.

typedef int (\*gcvisitobjects\_t)([PyObject](structures.html#c.PyObject "PyObject") \*object, void \*arg)[Â¶](#c.gcvisitobjects_t "Link to this definition")
:   Type of the visitor function to be passed to [`PyUnstable_GC_VisitObjects()`](#c.PyUnstable_GC_VisitObjects "PyUnstable_GC_VisitObjects").
    *arg* is the same as the *arg* passed to `PyUnstable_GC_VisitObjects`.
    Return `1` to continue iteration, return `0` to stop iteration. Other return
    values are reserved for now so behavior on returning anything else is undefined.

    Added in version 3.12.
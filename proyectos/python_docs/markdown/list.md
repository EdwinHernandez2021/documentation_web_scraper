# List Objects[Â¶](#list-objects "Link to this heading")

type PyListObject[Â¶](#c.PyListObject "Link to this definition")
:   This subtype of [`PyObject`](structures.html#c.PyObject "PyObject") represents a Python list object.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyList\_Type[Â¶](#c.PyList_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") represents the Python list type.
    This is the same object as [`list`](../library/stdtypes.html#list "list") in the Python layer.

int PyList\_Check([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyList_Check "Link to this definition")
:   *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return true if *p* is a list object or an instance of a subtype of the list
    type. This function always succeeds.

int PyList\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyList_CheckExact "Link to this definition")
:   *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return true if *p* is a list object, but not an instance of a subtype of
    the list type. This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyList\_New([Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") len)[Â¶](#c.PyList_New "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return a new list of length *len* on success, or `NULL` on failure.

    Note

    If *len* is greater than zero, the returned list objectâs items are
    set to `NULL`. Thus you cannot use abstract API functions such as
    [`PySequence_SetItem()`](sequence.html#c.PySequence_SetItem "PySequence_SetItem") or expose the object to Python code before
    setting all items to a real object with [`PyList_SetItem()`](#c.PyList_SetItem "PyList_SetItem") or
    [`PyList_SET_ITEM()`](#c.PyList_SET_ITEM "PyList_SET_ITEM"). The following APIs are safe APIs before
    the list is fully initialized: `PyList_SetItem()` and `PyList_SET_ITEM()`.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyList\_Size([PyObject](structures.html#c.PyObject "PyObject") \*list)[Â¶](#c.PyList_Size "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return the length of the list object in *list*; this is equivalent to
    `len(list)` on a list object.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyList\_GET\_SIZE([PyObject](structures.html#c.PyObject "PyObject") \*list)[Â¶](#c.PyList_GET_SIZE "Link to this definition")
:   *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Similar to [`PyList_Size()`](#c.PyList_Size "PyList_Size"), but without error checking.

[PyObject](structures.html#c.PyObject "PyObject") \*PyList\_GetItemRef([PyObject](structures.html#c.PyObject "PyObject") \*list, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") index)[Â¶](#c.PyList_GetItemRef "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.13.* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return the object at position *index* in the list pointed to by *list*. The
    position must be non-negative; indexing from the end of the list is not
    supported. If *index* is out of bounds (`<0 or >=len(list)`),
    return `NULL` and set an [`IndexError`](../library/exceptions.html#IndexError "IndexError") exception.

    Added in version 3.13.

[PyObject](structures.html#c.PyObject "PyObject") \*PyList\_GetItem([PyObject](structures.html#c.PyObject "PyObject") \*list, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") index)[Â¶](#c.PyList_GetItem "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Like [`PyList_GetItemRef()`](#c.PyList_GetItemRef "PyList_GetItemRef"), but returns a
    [borrowed reference](../glossary.html#term-borrowed-reference) instead of a [strong reference](../glossary.html#term-strong-reference).

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), the returned
    [borrowed reference](../glossary.html#term-borrowed-reference) may become invalid if another thread modifies
    the list concurrently. Prefer [`PyList_GetItemRef()`](#c.PyList_GetItemRef "PyList_GetItemRef"), which returns
    a [strong reference](../glossary.html#term-strong-reference).

[PyObject](structures.html#c.PyObject "PyObject") \*PyList\_GET\_ITEM([PyObject](structures.html#c.PyObject "PyObject") \*list, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i)[Â¶](#c.PyList_GET_ITEM "Link to this definition")
:   *Return value: Borrowed reference.* *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Similar to [`PyList_GetItem()`](#c.PyList_GetItem "PyList_GetItem"), but without error checking.

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), the returned
    [borrowed reference](../glossary.html#term-borrowed-reference) may become invalid if another thread modifies
    the list concurrently. Prefer [`PyList_GetItemRef()`](#c.PyList_GetItemRef "PyList_GetItemRef"), which returns
    a [strong reference](../glossary.html#term-strong-reference).

int PyList\_SetItem([PyObject](structures.html#c.PyObject "PyObject") \*list, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") index, [PyObject](structures.html#c.PyObject "PyObject") \*item)[Â¶](#c.PyList_SetItem "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Set the item at index *index* in list to *item*. Return `0` on success.
    If *index* is out of bounds, return `-1` and set an [`IndexError`](../library/exceptions.html#IndexError "IndexError")
    exception.

    Note

    This function âstealsâ a reference to *item* and discards a reference to
    an item already in the list at the affected position.

void PyList\_SET\_ITEM([PyObject](structures.html#c.PyObject "PyObject") \*list, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i, [PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyList_SET_ITEM "Link to this definition")
:   *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Macro form of [`PyList_SetItem()`](#c.PyList_SetItem "PyList_SetItem") without error checking. This is
    normally only used to fill in new lists where there is no previous content.

    Bounds checking is performed as an assertion if Python is built in
    [debug mode](../using/configure.html#debug-build) or [`with assertions`](../using/configure.html#cmdoption-with-assertions).

    Note

    This macro âstealsâ a reference to *item*, and, unlike
    [`PyList_SetItem()`](#c.PyList_SetItem "PyList_SetItem"), does *not* discard a reference to any item that
    is being replaced; any reference in *list* at position *i* will be
    leaked.

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), this macro has no internal
    synchronization. It is normally only used to fill in new lists where no
    other thread has a reference to the list. If the list may be shared,
    use [`PyList_SetItem()`](#c.PyList_SetItem "PyList_SetItem") instead, which uses a [per-object
    lock](../glossary.html#term-per-object-lock).

int PyList\_Insert([PyObject](structures.html#c.PyObject "PyObject") \*list, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") index, [PyObject](structures.html#c.PyObject "PyObject") \*item)[Â¶](#c.PyList_Insert "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Insert the item *item* into list *list* in front of index *index*. Return
    `0` if successful; return `-1` and set an exception if unsuccessful.
    Analogous to `list.insert(index, item)`.

int PyList\_Append([PyObject](structures.html#c.PyObject "PyObject") \*list, [PyObject](structures.html#c.PyObject "PyObject") \*item)[Â¶](#c.PyList_Append "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Append the object *item* at the end of list *list*. Return `0` if
    successful; return `-1` and set an exception if unsuccessful. Analogous
    to `list.append(item)`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyList\_GetSlice([PyObject](structures.html#c.PyObject "PyObject") \*list, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") low, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") high)[Â¶](#c.PyList_GetSlice "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return a list of the objects in *list* containing the objects *between* *low*
    and *high*. Return `NULL` and set an exception if unsuccessful. Analogous
    to `list[low:high]`. Indexing from the end of the list is not supported.

int PyList\_SetSlice([PyObject](structures.html#c.PyObject "PyObject") \*list, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") low, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") high, [PyObject](structures.html#c.PyObject "PyObject") \*itemlist)[Â¶](#c.PyList_SetSlice "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Set the slice of *list* between *low* and *high* to the contents of
    *itemlist*. Analogous to `list[low:high] = itemlist`. The *itemlist* may
    be `NULL`, indicating the assignment of an empty list (slice deletion).
    Return `0` on success, `-1` on failure. Indexing from the end of the
    list is not supported.

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), when *itemlist* is a [`list`](../library/stdtypes.html#list "list"),
    both *list* and *itemlist* are locked for the duration of the operation.
    For other iterables (or `NULL`), only *list* is locked.

int PyList\_Extend([PyObject](structures.html#c.PyObject "PyObject") \*list, [PyObject](structures.html#c.PyObject "PyObject") \*iterable)[Â¶](#c.PyList_Extend "Link to this definition")
:   *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Extend *list* with the contents of *iterable*. This is the same as
    `PyList_SetSlice(list, PY_SSIZE_T_MAX, PY_SSIZE_T_MAX, iterable)`
    and analogous to `list.extend(iterable)` or `list += iterable`.

    Raise an exception and return `-1` if *list* is not a [`list`](../library/stdtypes.html#list "list")
    object. Return 0 on success.

    Added in version 3.13.

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), when *iterable* is a [`list`](../library/stdtypes.html#list "list"),
    [`set`](../library/stdtypes.html#set "set"), [`dict`](../library/stdtypes.html#dict "dict"), or dict view, both *list* and *iterable*
    (or its underlying dict) are locked for the duration of the operation.
    For other iterables, only *list* is locked; *iterable* may be
    concurrently modified by another thread.

int PyList\_Clear([PyObject](structures.html#c.PyObject "PyObject") \*list)[Â¶](#c.PyList_Clear "Link to this definition")
:   *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Remove all items from *list*. This is the same as
    `PyList_SetSlice(list, 0, PY_SSIZE_T_MAX, NULL)` and analogous to
    `list.clear()` or `del list[:]`.

    Raise an exception and return `-1` if *list* is not a [`list`](../library/stdtypes.html#list "list")
    object. Return 0 on success.

    Added in version 3.13.

int PyList\_Sort([PyObject](structures.html#c.PyObject "PyObject") \*list)[Â¶](#c.PyList_Sort "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Sort the items of *list* in place. Return `0` on success, `-1` on
    failure. This is equivalent to `list.sort()`.

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), element comparison via
    [`__lt__()`](../reference/datamodel.html#object.__lt__ "object.__lt__") can execute arbitrary Python code, during which
    the [per-object lock](../glossary.html#term-per-object-lock) may be temporarily released. For built-in
    types ([`str`](../library/stdtypes.html#str "str"), [`int`](../library/functions.html#int "int"), [`float`](../library/functions.html#float "float")), the lock is not
    released during comparison.

int PyList\_Reverse([PyObject](structures.html#c.PyObject "PyObject") \*list)[Â¶](#c.PyList_Reverse "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Reverse the items of *list* in place. Return `0` on success, `-1` on
    failure. This is the equivalent of `list.reverse()`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyList\_AsTuple([PyObject](structures.html#c.PyObject "PyObject") \*list)[Â¶](#c.PyList_AsTuple "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return a new tuple object containing the contents of *list*; equivalent to
    `tuple(list)`.
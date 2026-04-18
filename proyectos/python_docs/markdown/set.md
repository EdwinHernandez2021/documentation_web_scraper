# Set Objects[Â¶](#set-objects "Link to this heading")

This section details the public API for [`set`](../library/stdtypes.html#set "set") and [`frozenset`](../library/stdtypes.html#frozenset "frozenset")
objects. Any functionality not listed below is best accessed using either
the abstract object protocol (including [`PyObject_CallMethod()`](call.html#c.PyObject_CallMethod "PyObject_CallMethod"),
[`PyObject_RichCompareBool()`](object.html#c.PyObject_RichCompareBool "PyObject_RichCompareBool"), [`PyObject_Hash()`](object.html#c.PyObject_Hash "PyObject_Hash"),
[`PyObject_Repr()`](object.html#c.PyObject_Repr "PyObject_Repr"), [`PyObject_IsTrue()`](object.html#c.PyObject_IsTrue "PyObject_IsTrue"), [`PyObject_Print()`](object.html#c.PyObject_Print "PyObject_Print"), and
[`PyObject_GetIter()`](object.html#c.PyObject_GetIter "PyObject_GetIter")) or the abstract number protocol (including
[`PyNumber_And()`](number.html#c.PyNumber_And "PyNumber_And"), [`PyNumber_Subtract()`](number.html#c.PyNumber_Subtract "PyNumber_Subtract"), [`PyNumber_Or()`](number.html#c.PyNumber_Or "PyNumber_Or"),
[`PyNumber_Xor()`](number.html#c.PyNumber_Xor "PyNumber_Xor"), [`PyNumber_InPlaceAnd()`](number.html#c.PyNumber_InPlaceAnd "PyNumber_InPlaceAnd"),
[`PyNumber_InPlaceSubtract()`](number.html#c.PyNumber_InPlaceSubtract "PyNumber_InPlaceSubtract"), [`PyNumber_InPlaceOr()`](number.html#c.PyNumber_InPlaceOr "PyNumber_InPlaceOr"), and
[`PyNumber_InPlaceXor()`](number.html#c.PyNumber_InPlaceXor "PyNumber_InPlaceXor")).

type PySetObject[Â¶](#c.PySetObject "Link to this definition")
:   This subtype of [`PyObject`](structures.html#c.PyObject "PyObject") is used to hold the internal data for both
    [`set`](../library/stdtypes.html#set "set") and [`frozenset`](../library/stdtypes.html#frozenset "frozenset") objects. It is like a [`PyDictObject`](dict.html#c.PyDictObject "PyDictObject")
    in that it is a fixed size for small sets (much like tuple storage) and will
    point to a separate, variable sized block of memory for medium and large sized
    sets (much like list storage). None of the fields of this structure should be
    considered public and all are subject to change. All access should be done through
    the documented API rather than by manipulating the values in the structure.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PySet\_Type[Â¶](#c.PySet_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This is an instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") representing the Python
    [`set`](../library/stdtypes.html#set "set") type.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyFrozenSet\_Type[Â¶](#c.PyFrozenSet_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This is an instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") representing the Python
    [`frozenset`](../library/stdtypes.html#frozenset "frozenset") type.

The following type check macros work on pointers to any Python object. Likewise,
the constructor functions work with any iterable Python object.

int PySet\_Check([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PySet_Check "Link to this definition")
:   Return true if *p* is a [`set`](../library/stdtypes.html#set "set") object or an instance of a subtype.
    This function always succeeds.

int PyFrozenSet\_Check([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyFrozenSet_Check "Link to this definition")
:   Return true if *p* is a [`frozenset`](../library/stdtypes.html#frozenset "frozenset") object or an instance of a
    subtype. This function always succeeds.

int PyAnySet\_Check([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyAnySet_Check "Link to this definition")
:   Return true if *p* is a [`set`](../library/stdtypes.html#set "set") object, a [`frozenset`](../library/stdtypes.html#frozenset "frozenset") object, or an
    instance of a subtype. This function always succeeds.

int PySet\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PySet_CheckExact "Link to this definition")
:   Return true if *p* is a [`set`](../library/stdtypes.html#set "set") object but not an instance of a
    subtype. This function always succeeds.

    Added in version 3.10.

int PyAnySet\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyAnySet_CheckExact "Link to this definition")
:   Return true if *p* is a [`set`](../library/stdtypes.html#set "set") object or a [`frozenset`](../library/stdtypes.html#frozenset "frozenset") object but
    not an instance of a subtype. This function always succeeds.

int PyFrozenSet\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyFrozenSet_CheckExact "Link to this definition")
:   Return true if *p* is a [`frozenset`](../library/stdtypes.html#frozenset "frozenset") object but not an instance of a
    subtype. This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PySet\_New([PyObject](structures.html#c.PyObject "PyObject") \*iterable)[Â¶](#c.PySet_New "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Return a new [`set`](../library/stdtypes.html#set "set") containing objects returned by the *iterable*. The
    *iterable* may be `NULL` to create a new empty set. Return the new set on
    success or `NULL` on failure. Raise [`TypeError`](../library/exceptions.html#TypeError "TypeError") if *iterable* is not
    actually iterable. The constructor is also useful for copying a set
    (`c=set(s)`).

    Note

    The operation is atomic on [free threading](../glossary.html#term-free-threaded-build)
    when *iterable* is a [`set`](../library/stdtypes.html#set "set"), [`frozenset`](../library/stdtypes.html#frozenset "frozenset") or [`dict`](../library/stdtypes.html#dict "dict").

[PyObject](structures.html#c.PyObject "PyObject") \*PyFrozenSet\_New([PyObject](structures.html#c.PyObject "PyObject") \*iterable)[Â¶](#c.PyFrozenSet_New "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Return a new [`frozenset`](../library/stdtypes.html#frozenset "frozenset") containing objects returned by the *iterable*.
    The *iterable* may be `NULL` to create a new empty frozenset. Return the new
    set on success or `NULL` on failure. Raise [`TypeError`](../library/exceptions.html#TypeError "TypeError") if *iterable* is
    not actually iterable.

    Note

    The operation is atomic on [free threading](../glossary.html#term-free-threaded-build)
    when *iterable* is a [`set`](../library/stdtypes.html#set "set"), [`frozenset`](../library/stdtypes.html#frozenset "frozenset") or [`dict`](../library/stdtypes.html#dict "dict").

The following functions and macros are available for instances of [`set`](../library/stdtypes.html#set "set")
or [`frozenset`](../library/stdtypes.html#frozenset "frozenset") or instances of their subtypes.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PySet\_Size([PyObject](structures.html#c.PyObject "PyObject") \*anyset)[Â¶](#c.PySet_Size "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return the length of a [`set`](../library/stdtypes.html#set "set") or [`frozenset`](../library/stdtypes.html#frozenset "frozenset") object. Equivalent to
    `len(anyset)`. Raises a [`SystemError`](../library/exceptions.html#SystemError "SystemError") if *anyset* is not a
    `set`, `frozenset`, or an instance of a subtype.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PySet\_GET\_SIZE([PyObject](structures.html#c.PyObject "PyObject") \*anyset)[Â¶](#c.PySet_GET_SIZE "Link to this definition")
:   *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Macro form of [`PySet_Size()`](#c.PySet_Size "PySet_Size") without error checking.

int PySet\_Contains([PyObject](structures.html#c.PyObject "PyObject") \*anyset, [PyObject](structures.html#c.PyObject "PyObject") \*key)[Â¶](#c.PySet_Contains "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Return `1` if found, `0` if not found, and `-1` if an error is encountered. Unlike
    the Python [`__contains__()`](../reference/datamodel.html#object.__contains__ "object.__contains__") method, this function does not automatically
    convert unhashable sets into temporary frozensets. Raise a [`TypeError`](../library/exceptions.html#TypeError "TypeError") if
    the *key* is unhashable. Raise [`SystemError`](../library/exceptions.html#SystemError "SystemError") if *anyset* is not a
    [`set`](../library/stdtypes.html#set "set"), [`frozenset`](../library/stdtypes.html#frozenset "frozenset"), or an instance of a subtype.

    Note

    The operation is atomic on [free threading](../glossary.html#term-free-threaded-build)
    when *key* is [`str`](../library/stdtypes.html#str "str"), [`int`](../library/functions.html#int "int"), [`float`](../library/functions.html#float "float"), [`bool`](../library/functions.html#bool "bool") or [`bytes`](../library/stdtypes.html#bytes "bytes").

int PySet\_Add([PyObject](structures.html#c.PyObject "PyObject") \*set, [PyObject](structures.html#c.PyObject "PyObject") \*key)[Â¶](#c.PySet_Add "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Add *key* to a [`set`](../library/stdtypes.html#set "set") instance. Also works with [`frozenset`](../library/stdtypes.html#frozenset "frozenset")
    instances (like [`PyTuple_SetItem()`](tuple.html#c.PyTuple_SetItem "PyTuple_SetItem") it can be used to fill in the values
    of brand new frozensets before they are exposed to other code). Return `0` on
    success or `-1` on failure. Raise a [`TypeError`](../library/exceptions.html#TypeError "TypeError") if the *key* is
    unhashable. Raise a [`MemoryError`](../library/exceptions.html#MemoryError "MemoryError") if there is no room to grow. Raise a
    [`SystemError`](../library/exceptions.html#SystemError "SystemError") if *set* is not an instance of `set` or its
    subtype.

    Note

    The operation is atomic on [free threading](../glossary.html#term-free-threaded-build)
    when *key* is [`str`](../library/stdtypes.html#str "str"), [`int`](../library/functions.html#int "int"), [`float`](../library/functions.html#float "float"), [`bool`](../library/functions.html#bool "bool") or [`bytes`](../library/stdtypes.html#bytes "bytes").

The following functions are available for instances of [`set`](../library/stdtypes.html#set "set") or its
subtypes but not for instances of [`frozenset`](../library/stdtypes.html#frozenset "frozenset") or its subtypes.

int PySet\_Discard([PyObject](structures.html#c.PyObject "PyObject") \*set, [PyObject](structures.html#c.PyObject "PyObject") \*key)[Â¶](#c.PySet_Discard "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Return `1` if found and removed, `0` if not found (no action taken), and `-1` if an
    error is encountered. Does not raise [`KeyError`](../library/exceptions.html#KeyError "KeyError") for missing keys. Raise a
    [`TypeError`](../library/exceptions.html#TypeError "TypeError") if the *key* is unhashable. Unlike the Python [`discard()`](../library/stdtypes.html#set.discard "set.discard")
    method, this function does not automatically convert unhashable sets into
    temporary frozensets. Raise [`SystemError`](../library/exceptions.html#SystemError "SystemError") if *set* is not an
    instance of [`set`](../library/stdtypes.html#set "set") or its subtype.

    Note

    The operation is atomic on [free threading](../glossary.html#term-free-threaded-build)
    when *key* is [`str`](../library/stdtypes.html#str "str"), [`int`](../library/functions.html#int "int"), [`float`](../library/functions.html#float "float"), [`bool`](../library/functions.html#bool "bool") or [`bytes`](../library/stdtypes.html#bytes "bytes").

[PyObject](structures.html#c.PyObject "PyObject") \*PySet\_Pop([PyObject](structures.html#c.PyObject "PyObject") \*set)[Â¶](#c.PySet_Pop "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return a new reference to an arbitrary object in the *set*, and removes the
    object from the *set*. Return `NULL` on failure. Raise [`KeyError`](../library/exceptions.html#KeyError "KeyError") if the
    set is empty. Raise a [`SystemError`](../library/exceptions.html#SystemError "SystemError") if *set* is not an instance of
    [`set`](../library/stdtypes.html#set "set") or its subtype.

int PySet\_Clear([PyObject](structures.html#c.PyObject "PyObject") \*set)[Â¶](#c.PySet_Clear "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Empty an existing set of all elements. Return `0` on
    success. Return `-1` and raise [`SystemError`](../library/exceptions.html#SystemError "SystemError") if *set* is not an instance of
    [`set`](../library/stdtypes.html#set "set") or its subtype.

    Note

    In the [free-threaded build](../glossary.html#term-free-threaded-build), the set is emptied before its entries
    are cleared, so other threads will observe an empty set rather than
    intermediate states.

## Deprecated API[Â¶](#deprecated-api "Link to this heading")

PySet\_MINSIZE[Â¶](#c.PySet_MINSIZE "Link to this definition")
:   A [soft deprecated](../glossary.html#term-soft-deprecated) constant representing the size of an internal
    preallocated table inside [`PySetObject`](#c.PySetObject "PySetObject") instances.

    This is documented solely for completeness, as there are no guarantees
    that a given version of CPython uses preallocated tables with a fixed
    size.
    In code that does not deal with unstable set internals,
    `PySet_MINSIZE` can be replaced with a small constant like `8`.

    If looking for the size of a set, use [`PySet_Size()`](#c.PySet_Size "PySet_Size") instead.
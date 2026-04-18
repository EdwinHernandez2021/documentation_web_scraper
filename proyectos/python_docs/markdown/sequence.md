# Sequence Protocol[Â¶](#sequence-protocol "Link to this heading")

int PySequence\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PySequence_Check "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return `1` if the object provides the sequence protocol, and `0` otherwise.
    Note that it returns `1` for Python classes with a [`__getitem__()`](../reference/datamodel.html#object.__getitem__ "object.__getitem__")
    method, unless they are [`dict`](../library/stdtypes.html#dict "dict") subclasses, since in general it
    is impossible to determine what type of keys the class supports. This
    function always succeeds.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PySequence\_Size([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PySequence_Size "Link to this definition")

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PySequence\_Length([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PySequence_Length "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Returns the number of objects in sequence *o* on success, and `-1` on
    failure. This is equivalent to the Python expression `len(o)`.

[PyObject](structures.html#c.PyObject "PyObject") \*PySequence\_Concat([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PySequence_Concat "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return the concatenation of *o1* and *o2* on success, and `NULL` on failure.
    This is the equivalent of the Python expression `o1 + o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PySequence\_Repeat([PyObject](structures.html#c.PyObject "PyObject") \*o, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") count)[Â¶](#c.PySequence_Repeat "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return the result of repeating sequence object *o* *count* times, or `NULL` on
    failure. This is the equivalent of the Python expression `o * count`.

[PyObject](structures.html#c.PyObject "PyObject") \*PySequence\_InPlaceConcat([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PySequence_InPlaceConcat "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return the concatenation of *o1* and *o2* on success, and `NULL` on failure.
    The operation is done *in-place* when *o1* supports it. This is the equivalent
    of the Python expression `o1 += o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PySequence\_InPlaceRepeat([PyObject](structures.html#c.PyObject "PyObject") \*o, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") count)[Â¶](#c.PySequence_InPlaceRepeat "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return the result of repeating sequence object *o* *count* times, or `NULL` on
    failure. The operation is done *in-place* when *o* supports it. This is the
    equivalent of the Python expression `o *= count`.

[PyObject](structures.html#c.PyObject "PyObject") \*PySequence\_GetItem([PyObject](structures.html#c.PyObject "PyObject") \*o, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i)[Â¶](#c.PySequence_GetItem "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return the *i*th element of *o*, or `NULL` on failure. This is the equivalent of
    the Python expression `o[i]`.

[PyObject](structures.html#c.PyObject "PyObject") \*PySequence\_GetSlice([PyObject](structures.html#c.PyObject "PyObject") \*o, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i1, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i2)[Â¶](#c.PySequence_GetSlice "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return the slice of sequence object *o* between *i1* and *i2*, or `NULL` on
    failure. This is the equivalent of the Python expression `o[i1:i2]`.

int PySequence\_SetItem([PyObject](structures.html#c.PyObject "PyObject") \*o, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i, [PyObject](structures.html#c.PyObject "PyObject") \*v)[Â¶](#c.PySequence_SetItem "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Assign object *v* to the *i*th element of *o*. Raise an exception
    and return `-1` on failure; return `0` on success. This
    is the equivalent of the Python statement `o[i] = v`. This function *does
    not* steal a reference to *v*.

    If *v* is `NULL`, the element is deleted, but this feature is
    deprecated in favour of using [`PySequence_DelItem()`](#c.PySequence_DelItem "PySequence_DelItem").

int PySequence\_DelItem([PyObject](structures.html#c.PyObject "PyObject") \*o, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i)[Â¶](#c.PySequence_DelItem "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Delete the *i*th element of object *o*. Returns `-1` on failure. This is the
    equivalent of the Python statement `del o[i]`.

int PySequence\_SetSlice([PyObject](structures.html#c.PyObject "PyObject") \*o, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i1, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i2, [PyObject](structures.html#c.PyObject "PyObject") \*v)[Â¶](#c.PySequence_SetSlice "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Assign the sequence object *v* to the slice in sequence object *o* from *i1* to
    *i2*. This is the equivalent of the Python statement `o[i1:i2] = v`.

int PySequence\_DelSlice([PyObject](structures.html#c.PyObject "PyObject") \*o, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i1, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i2)[Â¶](#c.PySequence_DelSlice "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Delete the slice in sequence object *o* from *i1* to *i2*. Returns `-1` on
    failure. This is the equivalent of the Python statement `del o[i1:i2]`.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PySequence\_Count([PyObject](structures.html#c.PyObject "PyObject") \*o, [PyObject](structures.html#c.PyObject "PyObject") \*value)[Â¶](#c.PySequence_Count "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the number of occurrences of *value* in *o*, that is, return the number
    of keys for which `o[key] == value`. On failure, return `-1`. This is
    equivalent to the Python expression `o.count(value)`.

int PySequence\_Contains([PyObject](structures.html#c.PyObject "PyObject") \*o, [PyObject](structures.html#c.PyObject "PyObject") \*value)[Â¶](#c.PySequence_Contains "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Determine if *o* contains *value*. If an item in *o* is equal to *value*,
    return `1`, otherwise return `0`. On error, return `-1`. This is
    equivalent to the Python expression `value in o`.

int PySequence\_In([PyObject](structures.html#c.PyObject "PyObject") \*o, [PyObject](structures.html#c.PyObject "PyObject") \*value)[Â¶](#c.PySequence_In "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Alias for [`PySequence_Contains()`](#c.PySequence_Contains "PySequence_Contains").

    Deprecated since version 3.14: The function is [soft deprecated](../glossary.html#term-soft-deprecated) and should no longer be used to
    write new code.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PySequence\_Index([PyObject](structures.html#c.PyObject "PyObject") \*o, [PyObject](structures.html#c.PyObject "PyObject") \*value)[Â¶](#c.PySequence_Index "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the first index *i* for which `o[i] == value`. On error, return
    `-1`. This is equivalent to the Python expression `o.index(value)`.

[PyObject](structures.html#c.PyObject "PyObject") \*PySequence\_List([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PySequence_List "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a list object with the same contents as the sequence or iterable *o*,
    or `NULL` on failure. The returned list is guaranteed to be new. This is
    equivalent to the Python expression `list(o)`.

[PyObject](structures.html#c.PyObject "PyObject") \*PySequence\_Tuple([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PySequence_Tuple "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a tuple object with the same contents as the sequence or iterable *o*,
    or `NULL` on failure. If *o* is a tuple, a new reference will be returned,
    otherwise a tuple will be constructed with the appropriate contents. This is
    equivalent to the Python expression `tuple(o)`.

[PyObject](structures.html#c.PyObject "PyObject") \*PySequence\_Fast([PyObject](structures.html#c.PyObject "PyObject") \*o, const char \*m)[Â¶](#c.PySequence_Fast "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return the sequence or iterable *o* as an object usable by the other
    `PySequence_Fast*` family of functions. If the object is not a sequence or
    iterable, raises [`TypeError`](../library/exceptions.html#TypeError "TypeError") with *m* as the message text. Returns
    `NULL` on failure.

    The `PySequence_Fast*` functions are thus named because they assume
    *o* is a [`PyTupleObject`](tuple.html#c.PyTupleObject "PyTupleObject") or a [`PyListObject`](list.html#c.PyListObject "PyListObject") and access
    the data fields of *o* directly.

    As a CPython implementation detail, if *o* is already a sequence or list, it
    will be returned.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PySequence\_Fast\_GET\_SIZE([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PySequence_Fast_GET_SIZE "Link to this definition")
:   Returns the length of *o*, assuming that *o* was returned by
    [`PySequence_Fast()`](#c.PySequence_Fast "PySequence_Fast") and that *o* is not `NULL`. The size can also be
    retrieved by calling [`PySequence_Size()`](#c.PySequence_Size "PySequence_Size") on *o*, but
    [`PySequence_Fast_GET_SIZE()`](#c.PySequence_Fast_GET_SIZE "PySequence_Fast_GET_SIZE") is faster because it can assume *o* is a
    list or tuple.

[PyObject](structures.html#c.PyObject "PyObject") \*PySequence\_Fast\_GET\_ITEM([PyObject](structures.html#c.PyObject "PyObject") \*o, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i)[Â¶](#c.PySequence_Fast_GET_ITEM "Link to this definition")
:   *Return value: Borrowed reference.*

    Return the *i*th element of *o*, assuming that *o* was returned by
    [`PySequence_Fast()`](#c.PySequence_Fast "PySequence_Fast"), *o* is not `NULL`, and that *i* is within bounds.

[PyObject](structures.html#c.PyObject "PyObject") \*\*PySequence\_Fast\_ITEMS([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PySequence_Fast_ITEMS "Link to this definition")
:   Return the underlying array of PyObject pointers. Assumes that *o* was returned
    by [`PySequence_Fast()`](#c.PySequence_Fast "PySequence_Fast") and *o* is not `NULL`.

    Note, if a list gets resized, the reallocation may relocate the items array.
    So, only use the underlying array pointer in contexts where the sequence
    cannot change.

[PyObject](structures.html#c.PyObject "PyObject") \*PySequence\_ITEM([PyObject](structures.html#c.PyObject "PyObject") \*o, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") i)[Â¶](#c.PySequence_ITEM "Link to this definition")
:   *Return value: New reference.*

    Return the *i*th element of *o* or `NULL` on failure. Faster form of
    [`PySequence_GetItem()`](#c.PySequence_GetItem "PySequence_GetItem") but without checking that
    [`PySequence_Check()`](#c.PySequence_Check "PySequence_Check") on *o* is true and without adjustment for negative
    indices.
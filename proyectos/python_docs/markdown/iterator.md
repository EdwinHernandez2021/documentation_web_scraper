# Iterator Objects[Â¶](#iterator-objects "Link to this heading")

Python provides two general-purpose iterator objects. The first, a sequence
iterator, works with an arbitrary sequence supporting the [`__getitem__()`](../reference/datamodel.html#object.__getitem__ "object.__getitem__")
method. The second works with a callable object and a sentinel value, calling
the callable for each item in the sequence, and ending the iteration when the
sentinel value is returned.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PySeqIter\_Type[Â¶](#c.PySeqIter_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Type object for iterator objects returned by [`PySeqIter_New()`](#c.PySeqIter_New "PySeqIter_New") and the
    one-argument form of the [`iter()`](../library/functions.html#iter "iter") built-in function for built-in sequence
    types.

int PySeqIter\_Check([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PySeqIter_Check "Link to this definition")
:   Return true if the type of *op* is [`PySeqIter_Type`](#c.PySeqIter_Type "PySeqIter_Type"). This function
    always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PySeqIter\_New([PyObject](structures.html#c.PyObject "PyObject") \*seq)[Â¶](#c.PySeqIter_New "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return an iterator that works with a general sequence object, *seq*. The
    iteration ends when the sequence raises [`IndexError`](../library/exceptions.html#IndexError "IndexError") for the subscripting
    operation.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyCallIter\_Type[Â¶](#c.PyCallIter_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Type object for iterator objects returned by [`PyCallIter_New()`](#c.PyCallIter_New "PyCallIter_New") and the
    two-argument form of the [`iter()`](../library/functions.html#iter "iter") built-in function.

int PyCallIter\_Check([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyCallIter_Check "Link to this definition")
:   Return true if the type of *op* is [`PyCallIter_Type`](#c.PyCallIter_Type "PyCallIter_Type"). This
    function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCallIter\_New([PyObject](structures.html#c.PyObject "PyObject") \*callable, [PyObject](structures.html#c.PyObject "PyObject") \*sentinel)[Â¶](#c.PyCallIter_New "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a new iterator. The first parameter, *callable*, can be any Python
    callable object that can be called with no parameters; each call to it should
    return the next item in the iteration. When *callable* returns a value equal to
    *sentinel*, the iteration will be terminated.

## Range Objects[Â¶](#range-objects "Link to this heading")

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyRange\_Type[Â¶](#c.PyRange_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    The type object for [`range`](../library/stdtypes.html#range "range") objects.

int PyRange\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyRange_Check "Link to this definition")
:   Return true if the object *o* is an instance of a [`range`](../library/stdtypes.html#range "range") object.
    This function always succeeds.

## Builtin Iterator Types[Â¶](#builtin-iterator-types "Link to this heading")

These are built-in iteration types that are included in Pythonâs C API, but
provide no additional functions. They are here for completeness.

| C type | Python type |
| --- | --- |
| [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyEnum\_Type[Â¶](#c.PyEnum_Type "Link to this definition")  *Part of the [Stable ABI](stable.html#stable).* | [`enumerate`](../library/functions.html#enumerate "enumerate") |
| [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyFilter\_Type[Â¶](#c.PyFilter_Type "Link to this definition")  *Part of the [Stable ABI](stable.html#stable).* | [`filter`](../library/functions.html#filter "filter") |
| [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyMap\_Type[Â¶](#c.PyMap_Type "Link to this definition")  *Part of the [Stable ABI](stable.html#stable).* | [`map`](../library/functions.html#map "map") |
| [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyReversed\_Type[Â¶](#c.PyReversed_Type "Link to this definition")  *Part of the [Stable ABI](stable.html#stable).* | [`reversed`](../library/functions.html#reversed "reversed") |
| [PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyZip\_Type[Â¶](#c.PyZip_Type "Link to this definition")  *Part of the [Stable ABI](stable.html#stable).* | [`zip`](../library/functions.html#zip "zip") |

## Other Iterator Objects[Â¶](#other-iterator-objects "Link to this heading")

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyByteArrayIter\_Type[Â¶](#c.PyByteArrayIter_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyBytesIter\_Type[Â¶](#c.PyBytesIter_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyListIter\_Type[Â¶](#c.PyListIter_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyListRevIter\_Type[Â¶](#c.PyListRevIter_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PySetIter\_Type[Â¶](#c.PySetIter_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyTupleIter\_Type[Â¶](#c.PyTupleIter_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyRangeIter\_Type[Â¶](#c.PyRangeIter_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyLongRangeIter\_Type[Â¶](#c.PyLongRangeIter_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyDictIterKey\_Type[Â¶](#c.PyDictIterKey_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyDictRevIterKey\_Type[Â¶](#c.PyDictRevIterKey_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.8.*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyDictIterValue\_Type[Â¶](#c.PyDictIterValue_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyDictRevIterValue\_Type[Â¶](#c.PyDictRevIterValue_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.8.*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyDictIterItem\_Type[Â¶](#c.PyDictIterItem_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyDictRevIterItem\_Type[Â¶](#c.PyDictRevIterItem_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.8.*

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyODictIter\_Type[Â¶](#c.PyODictIter_Type "Link to this definition")
:   Type objects for iterators of various built-in objects.

    Do not create instances of these directly; prefer calling
    [`PyObject_GetIter()`](object.html#c.PyObject_GetIter "PyObject_GetIter") instead.

    Note that there is no guarantee that a given built-in type uses a given iterator
    type. For example, iterating over [`range`](../library/stdtypes.html#range "range") will use one of two iterator
    types depending on the size of the range. Other types may start using a
    similar scheme in the future, without warning.
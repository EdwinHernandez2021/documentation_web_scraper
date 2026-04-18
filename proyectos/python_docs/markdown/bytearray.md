# Byte Array Objects[Â¶](#byte-array-objects "Link to this heading")

type PyByteArrayObject[Â¶](#c.PyByteArrayObject "Link to this definition")
:   This subtype of [`PyObject`](structures.html#c.PyObject "PyObject") represents a Python bytearray object.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyByteArray\_Type[Â¶](#c.PyByteArray_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") represents the Python bytearray type;
    it is the same object as [`bytearray`](../library/stdtypes.html#bytearray "bytearray") in the Python layer.

## Type check macros[Â¶](#type-check-macros "Link to this heading")

int PyByteArray\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyByteArray_Check "Link to this definition")
:   Return true if the object *o* is a bytearray object or an instance of a
    subtype of the bytearray type. This function always succeeds.

int PyByteArray\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyByteArray_CheckExact "Link to this definition")
:   Return true if the object *o* is a bytearray object, but not an instance of a
    subtype of the bytearray type. This function always succeeds.

## Direct API functions[Â¶](#direct-api-functions "Link to this heading")

[PyObject](structures.html#c.PyObject "PyObject") \*PyByteArray\_FromObject([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyByteArray_FromObject "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Return a new bytearray object from any object, *o*, that implements the
    [buffer protocol](buffer.html#bufferobjects).

    On failure, return `NULL` with an exception set.

    Note

    If the object implements the buffer protocol, then the buffer
    must not be mutated while the bytearray object is being created.

[PyObject](structures.html#c.PyObject "PyObject") \*PyByteArray\_FromStringAndSize(const char \*string, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") len)[Â¶](#c.PyByteArray_FromStringAndSize "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Create a new bytearray object from *string* and its length, *len*.

    On failure, return `NULL` with an exception set.

[PyObject](structures.html#c.PyObject "PyObject") \*PyByteArray\_Concat([PyObject](structures.html#c.PyObject "PyObject") \*a, [PyObject](structures.html#c.PyObject "PyObject") \*b)[Â¶](#c.PyByteArray_Concat "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Concat bytearrays *a* and *b* and return a new bytearray with the result.

    On failure, return `NULL` with an exception set.

    Note

    If the object implements the buffer protocol, then the buffer
    must not be mutated while the bytearray object is being created.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyByteArray\_Size([PyObject](structures.html#c.PyObject "PyObject") \*bytearray)[Â¶](#c.PyByteArray_Size "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return the size of *bytearray* after checking for a `NULL` pointer.

char \*PyByteArray\_AsString([PyObject](structures.html#c.PyObject "PyObject") \*bytearray)[Â¶](#c.PyByteArray_AsString "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Return the contents of *bytearray* as a char array after checking for a
    `NULL` pointer. The returned array always has an extra
    null byte appended.

    Note

    It is not thread-safe to mutate the bytearray object while using the returned char array.

int PyByteArray\_Resize([PyObject](structures.html#c.PyObject "PyObject") \*bytearray, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") len)[Â¶](#c.PyByteArray_Resize "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Resize the internal buffer of *bytearray* to *len*.
    Failure is a `-1` return with an exception set.

    Changed in version 3.14: A negative *len* will now result in an exception being set and -1 returned.

## Macros[Â¶](#macros "Link to this heading")

These macros trade safety for speed and they donât check pointers.

char \*PyByteArray\_AS\_STRING([PyObject](structures.html#c.PyObject "PyObject") \*bytearray)[Â¶](#c.PyByteArray_AS_STRING "Link to this definition")
:   *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Similar to [`PyByteArray_AsString()`](#c.PyByteArray_AsString "PyByteArray_AsString"), but without error checking.

    Note

    It is not thread-safe to mutate the bytearray object while using the returned char array.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyByteArray\_GET\_SIZE([PyObject](structures.html#c.PyObject "PyObject") \*bytearray)[Â¶](#c.PyByteArray_GET_SIZE "Link to this definition")
:   *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Similar to [`PyByteArray_Size()`](#c.PyByteArray_Size "PyByteArray_Size"), but without error checking.
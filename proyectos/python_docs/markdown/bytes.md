# Bytes Objects[Â¶](#bytes-objects "Link to this heading")

These functions raise [`TypeError`](../library/exceptions.html#TypeError "TypeError") when expecting a bytes parameter and
called with a non-bytes parameter.

type PyBytesObject[Â¶](#c.PyBytesObject "Link to this definition")
:   This subtype of [`PyObject`](structures.html#c.PyObject "PyObject") represents a Python bytes object.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyBytes\_Type[Â¶](#c.PyBytes_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") represents the Python bytes type; it
    is the same object as [`bytes`](../library/stdtypes.html#bytes "bytes") in the Python layer.

int PyBytes\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyBytes_Check "Link to this definition")
:   Return true if the object *o* is a bytes object or an instance of a subtype
    of the bytes type. This function always succeeds.

int PyBytes\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyBytes_CheckExact "Link to this definition")
:   Return true if the object *o* is a bytes object, but not an instance of a
    subtype of the bytes type. This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyBytes\_FromString(const char \*v)[Â¶](#c.PyBytes_FromString "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return a new bytes object with a copy of the string *v* as value on success,
    and `NULL` on failure. The parameter *v* must not be `NULL`; it will not be
    checked.

[PyObject](structures.html#c.PyObject "PyObject") \*PyBytes\_FromStringAndSize(const char \*v, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") len)[Â¶](#c.PyBytes_FromStringAndSize "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return a new bytes object with a copy of the string *v* as value and length
    *len* on success, and `NULL` on failure. If *v* is `NULL`, the contents of
    the bytes object are uninitialized.

[PyObject](structures.html#c.PyObject "PyObject") \*PyBytes\_FromFormat(const char \*format, ...)[Â¶](#c.PyBytes_FromFormat "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Take a C `printf()`-style *format* string and a variable number of
    arguments, calculate the size of the resulting Python bytes object and return
    a bytes object with the values formatted into it. The variable arguments
    must be C types and must correspond exactly to the format characters in the
    *format* string. The following format characters are allowed:

    | Format Characters | Type | Comment |
    | --- | --- | --- |
    | `%%` | *n/a* | The literal % character. |
    | `%c` | int | A single byte, represented as a C int. |
    | `%d` | int | Equivalent to `printf("%d")`. [[1]](#id9) |
    | `%u` | unsigned int | Equivalent to `printf("%u")`. [[1]](#id9) |
    | `%ld` | long | Equivalent to `printf("%ld")`. [[1]](#id9) |
    | `%lu` | unsigned long | Equivalent to `printf("%lu")`. [[1]](#id9) |
    | `%zd` | [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") | Equivalent to `printf("%zd")`. [[1]](#id9) |
    | `%zu` | size\_t | Equivalent to `printf("%zu")`. [[1]](#id9) |
    | `%i` | int | Equivalent to `printf("%i")`. [[1]](#id9) |
    | `%x` | int | Equivalent to `printf("%x")`. [[1]](#id9) |
    | `%s` | const char\* | A null-terminated C character array. |
    | `%p` | const void\* | The hex representation of a C pointer. Mostly equivalent to `printf("%p")` except that it is guaranteed to start with the literal `0x` regardless of what the platformâs `printf` yields. |

    An unrecognized format character causes all the rest of the format string to be
    copied as-is to the result object, and any extra arguments discarded.

    [1]
    ([1](#id1),[2](#id2),[3](#id3),[4](#id4),[5](#id5),[6](#id6),[7](#id7),[8](#id8))

    For integer specifiers (d, u, ld, lu, zd, zu, i, x): the 0-conversion
    flag has effect even when a precision is given.

[PyObject](structures.html#c.PyObject "PyObject") \*PyBytes\_FromFormatV(const char \*format, va\_list vargs)[Â¶](#c.PyBytes_FromFormatV "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Identical to [`PyBytes_FromFormat()`](#c.PyBytes_FromFormat "PyBytes_FromFormat") except that it takes exactly two
    arguments.

[PyObject](structures.html#c.PyObject "PyObject") \*PyBytes\_FromObject([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyBytes_FromObject "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Return the bytes representation of object *o* that implements the buffer
    protocol.

    Note

    If the object implements the buffer protocol, then the buffer
    must not be mutated while the bytes object is being created.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyBytes\_Size([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyBytes_Size "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Return the length of the bytes in bytes object *o*.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyBytes\_GET\_SIZE([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyBytes_GET_SIZE "Link to this definition")
:   *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Similar to [`PyBytes_Size()`](#c.PyBytes_Size "PyBytes_Size"), but without error checking.

char \*PyBytes\_AsString([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyBytes_AsString "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Return a pointer to the contents of *o*. The pointer
    refers to the internal buffer of *o*, which consists of `len(o) + 1`
    bytes. The last byte in the buffer is always null, regardless of
    whether there are any other null bytes. The data must not be
    modified in any way, unless the object was just created using
    `PyBytes_FromStringAndSize(NULL, size)`. It must not be deallocated. If
    *o* is not a bytes object at all, [`PyBytes_AsString()`](#c.PyBytes_AsString "PyBytes_AsString") returns `NULL`
    and raises [`TypeError`](../library/exceptions.html#TypeError "TypeError").

char \*PyBytes\_AS\_STRING([PyObject](structures.html#c.PyObject "PyObject") \*string)[Â¶](#c.PyBytes_AS_STRING "Link to this definition")
:   *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Similar to [`PyBytes_AsString()`](#c.PyBytes_AsString "PyBytes_AsString"), but without error checking.

int PyBytes\_AsStringAndSize([PyObject](structures.html#c.PyObject "PyObject") \*obj, char \*\*buffer, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") \*length)[Â¶](#c.PyBytes_AsStringAndSize "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe to call from multiple threads with external synchronization only](../library/threadsafety.html#threadsafety-level-compatible).*

    Return the null-terminated contents of the object *obj*
    through the output variables *buffer* and *length*.
    Returns `0` on success.

    If *length* is `NULL`, the bytes object
    may not contain embedded null bytes;
    if it does, the function returns `-1` and a [`ValueError`](../library/exceptions.html#ValueError "ValueError") is raised.

    The buffer refers to an internal buffer of *obj*, which includes an
    additional null byte at the end (not counted in *length*). The data
    must not be modified in any way, unless the object was just created using
    `PyBytes_FromStringAndSize(NULL, size)`. It must not be deallocated. If
    *obj* is not a bytes object at all, [`PyBytes_AsStringAndSize()`](#c.PyBytes_AsStringAndSize "PyBytes_AsStringAndSize")
    returns `-1` and raises [`TypeError`](../library/exceptions.html#TypeError "TypeError").

    Changed in version 3.5: Previously, [`TypeError`](../library/exceptions.html#TypeError "TypeError") was raised when embedded null bytes were
    encountered in the bytes object.

void PyBytes\_Concat([PyObject](structures.html#c.PyObject "PyObject") \*\*bytes, [PyObject](structures.html#c.PyObject "PyObject") \*newpart)[Â¶](#c.PyBytes_Concat "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Create a new bytes object in *\*bytes* containing the contents of *newpart*
    appended to *bytes*; the caller will own the new reference. The reference to
    the old value of *bytes* will be stolen. If the new object cannot be
    created, the old reference to *bytes* will still be discarded and the value
    of *\*bytes* will be set to `NULL`; the appropriate exception will be set.

    Note

    If *newpart* implements the buffer protocol, then the buffer
    must not be mutated while the new bytes object is being created.

void PyBytes\_ConcatAndDel([PyObject](structures.html#c.PyObject "PyObject") \*\*bytes, [PyObject](structures.html#c.PyObject "PyObject") \*newpart)[Â¶](#c.PyBytes_ConcatAndDel "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Create a new bytes object in *\*bytes* containing the contents of *newpart*
    appended to *bytes*. This version releases the [strong reference](../glossary.html#term-strong-reference)
    to *newpart* (i.e. decrements its reference count).

    Note

    If *newpart* implements the buffer protocol, then the buffer
    must not be mutated while the new bytes object is being created.

[PyObject](structures.html#c.PyObject "PyObject") \*PyBytes\_Join([PyObject](structures.html#c.PyObject "PyObject") \*sep, [PyObject](structures.html#c.PyObject "PyObject") \*iterable)[Â¶](#c.PyBytes_Join "Link to this definition")
:   *Thread safety: [Safe for concurrent use on the same object](../library/threadsafety.html#threadsafety-level-shared).*

    Similar to `sep.join(iterable)` in Python.

    *sep* must be Python [`bytes`](../library/stdtypes.html#bytes "bytes") object.
    (Note that [`PyUnicode_Join()`](unicode.html#c.PyUnicode_Join "PyUnicode_Join") accepts `NULL` separator and treats
    it as a space, whereas [`PyBytes_Join()`](#c.PyBytes_Join "PyBytes_Join") doesnât accept `NULL`
    separator.)

    *iterable* must be an iterable object yielding objects that implement the
    [buffer protocol](buffer.html#bufferobjects).

    On success, return a new [`bytes`](../library/stdtypes.html#bytes "bytes") object.
    On error, set an exception and return `NULL`.

    Added in version 3.14.

    Note

    If *iterable* objects implement the buffer protocol, then the buffers
    must not be mutated while the new bytes object is being created.

int \_PyBytes\_Resize([PyObject](structures.html#c.PyObject "PyObject") \*\*bytes, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") newsize)[Â¶](#c._PyBytes_Resize "Link to this definition")
:   *Thread safety: [Safe to call without external synchronization on distinct objects](../library/threadsafety.html#threadsafety-level-distinct).*

    Resize a bytes object. *newsize* will be the new length of the bytes object.
    You can think of it as creating a new bytes object and destroying the old
    one, only more efficiently.
    Pass the address of an
    existing bytes object as an lvalue (it may be written into), and the new size
    desired. On success, *\*bytes* holds the resized bytes object and `0` is
    returned; the address in *\*bytes* may differ from its input value. If the
    reallocation fails, the original bytes object at *\*bytes* is deallocated,
    *\*bytes* is set to `NULL`, [`MemoryError`](../library/exceptions.html#MemoryError "MemoryError") is set, and `-1` is
    returned.

[PyObject](structures.html#c.PyObject "PyObject") \*PyBytes\_Repr([PyObject](structures.html#c.PyObject "PyObject") \*bytes, int smartquotes)[Â¶](#c.PyBytes_Repr "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Get the string representation of *bytes*. This function is currently used to
    implement `bytes.__repr__()` in Python.

    This function does not do type checking; it is undefined behavior to pass
    *bytes* as a non-bytes object or `NULL`.

    If *smartquotes* is true, the representation will use a double-quoted string
    instead of single-quoted string when single-quotes are present in *bytes*.
    For example, the byte string `'Python'` would be represented as
    `b"'Python'"` when *smartquotes* is true, or `b'\'Python\''` when it is
    false.

    On success, this function returns a [strong reference](../glossary.html#term-strong-reference) to a
    [`str`](../library/stdtypes.html#str "str") object containing the representation. On failure, this
    returns `NULL` with an exception set.

[PyObject](structures.html#c.PyObject "PyObject") \*PyBytes\_DecodeEscape(const char \*s, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") len, const char \*errors, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") unicode, const char \*recode\_encoding)[Â¶](#c.PyBytes_DecodeEscape "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).* *Thread safety: [Atomic](../library/threadsafety.html#threadsafety-level-atomic).*

    Unescape a backslash-escaped string *s*. *s* must not be `NULL`.
    *len* must be the size of *s*.

    *errors* must be one of `"strict"`, `"replace"`, or `"ignore"`. If
    *errors* is `NULL`, then `"strict"` is used by default.

    On success, this function returns a [strong reference](../glossary.html#term-strong-reference) to a Python
    [`bytes`](../library/stdtypes.html#bytes "bytes") object containing the unescaped string. On failure, this
    function returns `NULL` with an exception set.

    Changed in version 3.9: *unicode* and *recode\_encoding* are now unused.
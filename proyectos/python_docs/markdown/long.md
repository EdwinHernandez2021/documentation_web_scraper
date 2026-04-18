# Integer Objects[Â¶](#integer-objects "Link to this heading")

All integers are implemented as âlongâ integer objects of arbitrary size.

On error, most `PyLong_As*` APIs return `(return type)-1` which cannot be
distinguished from a number. Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to disambiguate.

type PyLongObject[Â¶](#c.PyLongObject "Link to this definition")
:   *Part of the [Limited API](stable.html#stable) (as an opaque struct).*

    This subtype of [`PyObject`](structures.html#c.PyObject "PyObject") represents a Python integer object.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyLong\_Type[Â¶](#c.PyLong_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") represents the Python integer type.
    This is the same object as [`int`](../library/functions.html#int "int") in the Python layer.

int PyLong\_Check([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyLong_Check "Link to this definition")
:   Return true if its argument is a [`PyLongObject`](#c.PyLongObject "PyLongObject") or a subtype of
    `PyLongObject`. This function always succeeds.

int PyLong\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyLong_CheckExact "Link to this definition")
:   Return true if its argument is a [`PyLongObject`](#c.PyLongObject "PyLongObject"), but not a subtype of
    `PyLongObject`. This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromLong(long v)[Â¶](#c.PyLong_FromLong "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a new [`PyLongObject`](#c.PyLongObject "PyLongObject") object from *v*, or `NULL` on failure.

    **CPython implementation detail:** CPython keeps an array of integer objects for all integers
    between `-5` and `256`. When you create an int in that range
    you actually just get back a reference to the existing object.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromUnsignedLong(unsigned long v)[Â¶](#c.PyLong_FromUnsignedLong "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a new [`PyLongObject`](#c.PyLongObject "PyLongObject") object from a C unsigned long, or
    `NULL` on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromSsize\_t([Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") v)[Â¶](#c.PyLong_FromSsize_t "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a new [`PyLongObject`](#c.PyLongObject "PyLongObject") object from a C [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t"), or
    `NULL` on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromSize\_t(size\_t v)[Â¶](#c.PyLong_FromSize_t "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a new [`PyLongObject`](#c.PyLongObject "PyLongObject") object from a C `size_t`, or
    `NULL` on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromLongLong(long long v)[Â¶](#c.PyLong_FromLongLong "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a new [`PyLongObject`](#c.PyLongObject "PyLongObject") object from a C long long, or `NULL`
    on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromInt32(int32\_t value)[Â¶](#c.PyLong_FromInt32 "Link to this definition")

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromInt64(int64\_t value)[Â¶](#c.PyLong_FromInt64 "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.14.*

    Return a new [`PyLongObject`](#c.PyLongObject "PyLongObject") object from a signed C
    int32\_t or int64\_t, or `NULL`
    with an exception set on failure.

    Added in version 3.14.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromUnsignedLongLong(unsigned long long v)[Â¶](#c.PyLong_FromUnsignedLongLong "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a new [`PyLongObject`](#c.PyLongObject "PyLongObject") object from a C unsigned long long,
    or `NULL` on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromUInt32(uint32\_t value)[Â¶](#c.PyLong_FromUInt32 "Link to this definition")

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromUInt64(uint64\_t value)[Â¶](#c.PyLong_FromUInt64 "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.14.*

    Return a new [`PyLongObject`](#c.PyLongObject "PyLongObject") object from an unsigned C
    uint32\_t or uint64\_t, or `NULL`
    with an exception set on failure.

    Added in version 3.14.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromDouble(double v)[Â¶](#c.PyLong_FromDouble "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a new [`PyLongObject`](#c.PyLongObject "PyLongObject") object from the integer part of *v*, or
    `NULL` on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromString(const char \*str, char \*\*pend, int base)[Â¶](#c.PyLong_FromString "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a new [`PyLongObject`](#c.PyLongObject "PyLongObject") based on the string value in *str*, which
    is interpreted according to the radix in *base*, or `NULL` on failure. If
    *pend* is non-`NULL`, *\*pend* will point to the end of *str* on success or
    to the first character that could not be processed on error. If *base* is `0`,
    *str* is interpreted using the [Integer literals](../reference/lexical_analysis.html#integers) definition; in this case, leading
    zeros in a non-zero decimal number raises a [`ValueError`](../library/exceptions.html#ValueError "ValueError"). If *base* is not
    `0`, it must be between `2` and `36`, inclusive. Leading and trailing
    whitespace and single underscores after a base specifier and between digits are
    ignored. If there are no digits or *str* is not NULL-terminated following the
    digits and trailing whitespace, `ValueError` will be raised.

    See also

    [`PyLong_AsNativeBytes()`](#c.PyLong_AsNativeBytes "PyLong_AsNativeBytes") and
    [`PyLong_FromNativeBytes()`](#c.PyLong_FromNativeBytes "PyLong_FromNativeBytes") functions can be used to convert
    a [`PyLongObject`](#c.PyLongObject "PyLongObject") to/from an array of bytes in base `256`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromUnicodeObject([PyObject](structures.html#c.PyObject "PyObject") \*u, int base)[Â¶](#c.PyLong_FromUnicodeObject "Link to this definition")
:   *Return value: New reference.*

    Convert a sequence of Unicode digits in the string *u* to a Python integer
    value.

    Added in version 3.3.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromVoidPtr(void \*p)[Â¶](#c.PyLong_FromVoidPtr "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Create a Python integer from the pointer *p*. The pointer value can be
    retrieved from the resulting value using [`PyLong_AsVoidPtr()`](#c.PyLong_AsVoidPtr "PyLong_AsVoidPtr").

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromNativeBytes(const void \*buffer, size\_t n\_bytes, int flags)[Â¶](#c.PyLong_FromNativeBytes "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.14.*

    Create a Python integer from the value contained in the first *n\_bytes* of
    *buffer*, interpreted as a twoâs-complement signed number.

    *flags* are as for [`PyLong_AsNativeBytes()`](#c.PyLong_AsNativeBytes "PyLong_AsNativeBytes"). Passing `-1` will select
    the native endian that CPython was compiled with and assume that the
    most-significant bit is a sign bit. Passing
    `Py_ASNATIVEBYTES_UNSIGNED_BUFFER` will produce the same result as calling
    [`PyLong_FromUnsignedNativeBytes()`](#c.PyLong_FromUnsignedNativeBytes "PyLong_FromUnsignedNativeBytes"). Other flags are ignored.

    Added in version 3.13.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_FromUnsignedNativeBytes(const void \*buffer, size\_t n\_bytes, int flags)[Â¶](#c.PyLong_FromUnsignedNativeBytes "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.14.*

    Create a Python integer from the value contained in the first *n\_bytes* of
    *buffer*, interpreted as an unsigned number.

    *flags* are as for [`PyLong_AsNativeBytes()`](#c.PyLong_AsNativeBytes "PyLong_AsNativeBytes"). Passing `-1` will select
    the native endian that CPython was compiled with and assume that the
    most-significant bit is not a sign bit. Flags other than endian are ignored.

    Added in version 3.13.

PyLong\_FromPid(pid)[Â¶](#c.PyLong_FromPid "Link to this definition")
:   Macro for creating a Python integer from a process identifier.

    This can be defined as an alias to [`PyLong_FromLong()`](#c.PyLong_FromLong "PyLong_FromLong") or
    [`PyLong_FromLongLong()`](#c.PyLong_FromLongLong "PyLong_FromLongLong"), depending on the size of the systemâs
    PID type.

    Added in version 3.2.

long PyLong\_AsLong([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyLong_AsLong "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a C long representation of *obj*. If *obj* is not an
    instance of [`PyLongObject`](#c.PyLongObject "PyLongObject"), first call its [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") method
    (if present) to convert it to a `PyLongObject`.

    Raise [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError") if the value of *obj* is out of range for a
    long.

    Returns `-1` on error. Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to disambiguate.

    Changed in version 3.8: Use [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") if available.

    Changed in version 3.10: This function will no longer use [`__int__()`](../reference/datamodel.html#object.__int__ "object.__int__").

    long PyLong\_AS\_LONG([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyLong_AS_LONG "Link to this definition")
    :   A [soft deprecated](../glossary.html#term-soft-deprecated) alias.
        Exactly equivalent to the preferred `PyLong_AsLong`. In particular,
        it can fail with [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError") or another exception.

        Deprecated since version 3.14: The function is soft deprecated.

int PyLong\_AsInt([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyLong_AsInt "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.13.*

    Similar to [`PyLong_AsLong()`](#c.PyLong_AsLong "PyLong_AsLong"), but store the result in a C
    int instead of a C long.

    Added in version 3.13.

long PyLong\_AsLongAndOverflow([PyObject](structures.html#c.PyObject "PyObject") \*obj, int \*overflow)[Â¶](#c.PyLong_AsLongAndOverflow "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a C long representation of *obj*. If *obj* is not an
    instance of [`PyLongObject`](#c.PyLongObject "PyLongObject"), first call its [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__")
    method (if present) to convert it to a `PyLongObject`.

    If the value of *obj* is greater than `LONG_MAX` or less than
    `LONG_MIN`, set *\*overflow* to `1` or `-1`, respectively, and
    return `-1`; otherwise, set *\*overflow* to `0`. If any other exception
    occurs set *\*overflow* to `0` and return `-1` as usual.

    Returns `-1` on error. Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to disambiguate.

    Changed in version 3.8: Use [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") if available.

    Changed in version 3.10: This function will no longer use [`__int__()`](../reference/datamodel.html#object.__int__ "object.__int__").

long long PyLong\_AsLongLong([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyLong_AsLongLong "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a C long long representation of *obj*. If *obj* is not an
    instance of [`PyLongObject`](#c.PyLongObject "PyLongObject"), first call its [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") method
    (if present) to convert it to a `PyLongObject`.

    Raise [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError") if the value of *obj* is out of range for a
    long long.

    Returns `-1` on error. Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to disambiguate.

    Changed in version 3.8: Use [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") if available.

    Changed in version 3.10: This function will no longer use [`__int__()`](../reference/datamodel.html#object.__int__ "object.__int__").

long long PyLong\_AsLongLongAndOverflow([PyObject](structures.html#c.PyObject "PyObject") \*obj, int \*overflow)[Â¶](#c.PyLong_AsLongLongAndOverflow "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a C long long representation of *obj*. If *obj* is not an
    instance of [`PyLongObject`](#c.PyLongObject "PyLongObject"), first call its [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") method
    (if present) to convert it to a `PyLongObject`.

    If the value of *obj* is greater than `LLONG_MAX` or less than
    `LLONG_MIN`, set *\*overflow* to `1` or `-1`, respectively,
    and return `-1`; otherwise, set *\*overflow* to `0`. If any other
    exception occurs set *\*overflow* to `0` and return `-1` as usual.

    Returns `-1` on error. Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to disambiguate.

    Added in version 3.2.

    Changed in version 3.8: Use [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") if available.

    Changed in version 3.10: This function will no longer use [`__int__()`](../reference/datamodel.html#object.__int__ "object.__int__").

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyLong\_AsSsize\_t([PyObject](structures.html#c.PyObject "PyObject") \*pylong)[Â¶](#c.PyLong_AsSsize_t "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a C [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") representation of *pylong*. *pylong* must
    be an instance of [`PyLongObject`](#c.PyLongObject "PyLongObject").

    Raise [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError") if the value of *pylong* is out of range for a
    [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t").

    Returns `-1` on error. Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to disambiguate.

unsigned long PyLong\_AsUnsignedLong([PyObject](structures.html#c.PyObject "PyObject") \*pylong)[Â¶](#c.PyLong_AsUnsignedLong "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a C unsigned long representation of *pylong*. *pylong*
    must be an instance of [`PyLongObject`](#c.PyLongObject "PyLongObject").

    Raise [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError") if the value of *pylong* is out of range for a
    unsigned long.

    Returns `(unsigned long)-1` on error.
    Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to disambiguate.

size\_t PyLong\_AsSize\_t([PyObject](structures.html#c.PyObject "PyObject") \*pylong)[Â¶](#c.PyLong_AsSize_t "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a C `size_t` representation of *pylong*. *pylong* must be
    an instance of [`PyLongObject`](#c.PyLongObject "PyLongObject").

    Raise [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError") if the value of *pylong* is out of range for a
    `size_t`.

    Returns `(size_t)-1` on error.
    Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to disambiguate.

unsigned long long PyLong\_AsUnsignedLongLong([PyObject](structures.html#c.PyObject "PyObject") \*pylong)[Â¶](#c.PyLong_AsUnsignedLongLong "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a C unsigned long long representation of *pylong*. *pylong*
    must be an instance of [`PyLongObject`](#c.PyLongObject "PyLongObject").

    Raise [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError") if the value of *pylong* is out of range for an
    unsigned long long.

    Returns `(unsigned long long)-1` on error.
    Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to disambiguate.

    Changed in version 3.1: A negative *pylong* now raises [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError"), not [`TypeError`](../library/exceptions.html#TypeError "TypeError").

unsigned long PyLong\_AsUnsignedLongMask([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyLong_AsUnsignedLongMask "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a C unsigned long representation of *obj*. If *obj* is not
    an instance of [`PyLongObject`](#c.PyLongObject "PyLongObject"), first call its [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__")
    method (if present) to convert it to a `PyLongObject`.

    If the value of *obj* is out of range for an unsigned long,
    return the reduction of that value modulo `ULONG_MAX + 1`.

    Returns `(unsigned long)-1` on error. Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to
    disambiguate.

    Changed in version 3.8: Use [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") if available.

    Changed in version 3.10: This function will no longer use [`__int__()`](../reference/datamodel.html#object.__int__ "object.__int__").

unsigned long long PyLong\_AsUnsignedLongLongMask([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyLong_AsUnsignedLongLongMask "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a C unsigned long long representation of *obj*. If *obj*
    is not an instance of [`PyLongObject`](#c.PyLongObject "PyLongObject"), first call its
    [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") method (if present) to convert it to a
    `PyLongObject`.

    If the value of *obj* is out of range for an unsigned long long,
    return the reduction of that value modulo `ULLONG_MAX + 1`.

    Returns `(unsigned long long)-1` on error. Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred")
    to disambiguate.

    Changed in version 3.8: Use [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") if available.

    Changed in version 3.10: This function will no longer use [`__int__()`](../reference/datamodel.html#object.__int__ "object.__int__").

int PyLong\_AsInt32([PyObject](structures.html#c.PyObject "PyObject") \*obj, int32\_t \*value)[Â¶](#c.PyLong_AsInt32 "Link to this definition")

int PyLong\_AsInt64([PyObject](structures.html#c.PyObject "PyObject") \*obj, int64\_t \*value)[Â¶](#c.PyLong_AsInt64 "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.14.*

    Set *\*value* to a signed C int32\_t or int64\_t
    representation of *obj*.

    If *obj* is not an instance of [`PyLongObject`](#c.PyLongObject "PyLongObject"), first call its
    [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") method (if present) to convert it to a
    `PyLongObject`.

    If the *obj* value is out of range, raise an [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError").

    Set *\*value* and return `0` on success.
    Set an exception and return `-1` on error.

    *value* must not be `NULL`.

    Added in version 3.14.

int PyLong\_AsUInt32([PyObject](structures.html#c.PyObject "PyObject") \*obj, uint32\_t \*value)[Â¶](#c.PyLong_AsUInt32 "Link to this definition")

int PyLong\_AsUInt64([PyObject](structures.html#c.PyObject "PyObject") \*obj, uint64\_t \*value)[Â¶](#c.PyLong_AsUInt64 "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.14.*

    Set *\*value* to an unsigned C uint32\_t or uint64\_t
    representation of *obj*.

    If *obj* is not an instance of [`PyLongObject`](#c.PyLongObject "PyLongObject"), first call its
    [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") method (if present) to convert it to a
    `PyLongObject`.

    * If *obj* is negative, raise a [`ValueError`](../library/exceptions.html#ValueError "ValueError").
    * If the *obj* value is out of range, raise an [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError").

    Set *\*value* and return `0` on success.
    Set an exception and return `-1` on error.

    *value* must not be `NULL`.

    Added in version 3.14.

double PyLong\_AsDouble([PyObject](structures.html#c.PyObject "PyObject") \*pylong)[Â¶](#c.PyLong_AsDouble "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a C double representation of *pylong*. *pylong* must be
    an instance of [`PyLongObject`](#c.PyLongObject "PyLongObject").

    Raise [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError") if the value of *pylong* is out of range for a
    double.

    Returns `-1.0` on error. Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to disambiguate.

void \*PyLong\_AsVoidPtr([PyObject](structures.html#c.PyObject "PyObject") \*pylong)[Â¶](#c.PyLong_AsVoidPtr "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Convert a Python integer *pylong* to a C void pointer.
    If *pylong* cannot be converted, an [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError") will be raised. This
    is only assured to produce a usable void pointer for values created
    with [`PyLong_FromVoidPtr()`](#c.PyLong_FromVoidPtr "PyLong_FromVoidPtr").

    Returns `NULL` on error. Use [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to disambiguate.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyLong\_AsNativeBytes([PyObject](structures.html#c.PyObject "PyObject") \*pylong, void \*buffer, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") n\_bytes, int flags)[Â¶](#c.PyLong_AsNativeBytes "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.14.*

    Copy the Python integer value *pylong* to a native *buffer* of size
    *n\_bytes*. The *flags* can be set to `-1` to behave similarly to a C cast,
    or to values documented below to control the behavior.

    Returns `-1` with an exception raised on error. This may happen if
    *pylong* cannot be interpreted as an integer, or if *pylong* was negative
    and the `Py_ASNATIVEBYTES_REJECT_NEGATIVE` flag was set.

    Otherwise, returns the number of bytes required to store the value.
    If this is equal to or less than *n\_bytes*, the entire value was copied.
    All *n\_bytes* of the buffer are written: remaining bytes filled by
    copies of the sign bit.

    If the returned value is greater than *n\_bytes*, the value was
    truncated: as many of the lowest bits of the value as could fit are written,
    and the higher bits are ignored. This matches the typical behavior
    of a C-style downcast.

    Note

    Overflow is not considered an error. If the returned value
    is larger than *n\_bytes*, most significant bits were discarded.

    `0` will never be returned.

    Values are always copied as twoâs-complement.

    Usage example:

    ```
    int32_t value;
    Py_ssize_t bytes = PyLong_AsNativeBytes(pylong, &value, sizeof(value), -1);
    if (bytes < 0) {
        // Failed. A Python exception was set with the reason.
        return NULL;
    }
    else if (bytes <= (Py_ssize_t)sizeof(value)) {
        // Success!
    }
    else {
        // Overflow occurred, but 'value' contains the truncated
        // lowest bits of pylong.
    }
    ```

    Passing zero to *n\_bytes* will return the size of a buffer that would
    be large enough to hold the value. This may be larger than technically
    necessary, but not unreasonably so. If *n\_bytes=0*, *buffer* may be
    `NULL`.

    Note

    Passing *n\_bytes=0* to this function is not an accurate way to determine
    the bit length of the value.

    To get at the entire Python value of an unknown size, the function can be
    called twice: first to determine the buffer size, then to fill it:

    ```
    // Ask how much space we need.
    Py_ssize_t expected = PyLong_AsNativeBytes(pylong, NULL, 0, -1);
    if (expected < 0) {
        // Failed. A Python exception was set with the reason.
        return NULL;
    }
    assert(expected != 0);  // Impossible per the API definition.
    uint8_t *bignum = malloc(expected);
    if (!bignum) {
        PyErr_SetString(PyExc_MemoryError, "bignum malloc failed.");
        return NULL;
    }
    // Safely get the entire value.
    Py_ssize_t bytes = PyLong_AsNativeBytes(pylong, bignum, expected, -1);
    if (bytes < 0) {  // Exception has been set.
        free(bignum);
        return NULL;
    }
    else if (bytes > expected) {  // This should not be possible.
        PyErr_SetString(PyExc_RuntimeError,
            "Unexpected bignum truncation after a size check.");
        free(bignum);
        return NULL;
    }
    // The expected success given the above pre-check.
    // ... use bignum ...
    free(bignum);
    ```

    *flags* is either `-1` (`Py_ASNATIVEBYTES_DEFAULTS`) to select defaults
    that behave most like a C cast, or a combination of the other flags in
    the table below.
    Note that `-1` cannot be combined with other flags.

    Currently, `-1` corresponds to
    `Py_ASNATIVEBYTES_NATIVE_ENDIAN | Py_ASNATIVEBYTES_UNSIGNED_BUFFER`.

    | Flag | Value |
    | --- | --- |
    | Py\_ASNATIVEBYTES\_DEFAULTS[Â¶](#c.Py_ASNATIVEBYTES_DEFAULTS "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.14.* | `-1` |
    | Py\_ASNATIVEBYTES\_BIG\_ENDIAN[Â¶](#c.Py_ASNATIVEBYTES_BIG_ENDIAN "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.14.* | `0` |
    | Py\_ASNATIVEBYTES\_LITTLE\_ENDIAN[Â¶](#c.Py_ASNATIVEBYTES_LITTLE_ENDIAN "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.14.* | `1` |
    | Py\_ASNATIVEBYTES\_NATIVE\_ENDIAN[Â¶](#c.Py_ASNATIVEBYTES_NATIVE_ENDIAN "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.14.* | `3` |
    | Py\_ASNATIVEBYTES\_UNSIGNED\_BUFFER[Â¶](#c.Py_ASNATIVEBYTES_UNSIGNED_BUFFER "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.14.* | `4` |
    | Py\_ASNATIVEBYTES\_REJECT\_NEGATIVE[Â¶](#c.Py_ASNATIVEBYTES_REJECT_NEGATIVE "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.14.* | `8` |
    | Py\_ASNATIVEBYTES\_ALLOW\_INDEX[Â¶](#c.Py_ASNATIVEBYTES_ALLOW_INDEX "Link to this definition")  *Part of the [Stable ABI](stable.html#stable) since version 3.14.* | `16` |

    Specifying `Py_ASNATIVEBYTES_NATIVE_ENDIAN` will override any other endian
    flags. Passing `2` is reserved.

    By default, sufficient buffer will be requested to include a sign bit.
    For example, when converting 128 with *n\_bytes=1*, the function will return
    2 (or more) in order to store a zero sign bit.

    If `Py_ASNATIVEBYTES_UNSIGNED_BUFFER` is specified, a zero sign bit
    will be omitted from size calculations. This allows, for example, 128 to fit
    in a single-byte buffer. If the destination buffer is later treated as
    signed, a positive input value may become negative.
    Note that the flag does not affect handling of negative values: for those,
    space for a sign bit is always requested.

    Specifying `Py_ASNATIVEBYTES_REJECT_NEGATIVE` causes an exception to be set
    if *pylong* is negative. Without this flag, negative values will be copied
    provided there is enough space for at least one sign bit, regardless of
    whether `Py_ASNATIVEBYTES_UNSIGNED_BUFFER` was specified.

    If `Py_ASNATIVEBYTES_ALLOW_INDEX` is specified and a non-integer value is
    passed, its [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") method will be called first. This may
    result in Python code executing and other threads being allowed to run, which
    could cause changes to other objects or values in use. When *flags* is
    `-1`, this option is not set, and non-integer values will raise
    [`TypeError`](../library/exceptions.html#TypeError "TypeError").

    Note

    With the default *flags* (`-1`, or *UNSIGNED\_BUFFER* without
    *REJECT\_NEGATIVE*), multiple Python integers can map to a single value
    without overflow. For example, both `255` and `-1` fit a single-byte
    buffer and set all its bits.
    This matches typical C cast behavior.

    Added in version 3.13.

PyLong\_AsPid(pid)[Â¶](#c.PyLong_AsPid "Link to this definition")
:   Macro for converting a Python integer into a process identifier.

    This can be defined as an alias to [`PyLong_AsLong()`](#c.PyLong_AsLong "PyLong_AsLong"),
    [`PyLong_FromLongLong()`](#c.PyLong_FromLongLong "PyLong_FromLongLong"), or [`PyLong_AsInt()`](#c.PyLong_AsInt "PyLong_AsInt"), depending on the
    size of the systemâs PID type.

    Added in version 3.2.

int PyLong\_GetSign([PyObject](structures.html#c.PyObject "PyObject") \*obj, int \*sign)[Â¶](#c.PyLong_GetSign "Link to this definition")
:   Get the sign of the integer object *obj*.

    On success, set *\*sign* to the integer sign (0, -1 or +1 for zero, negative or
    positive integer, respectively) and return 0.

    On failure, return -1 with an exception set. This function always succeeds
    if *obj* is a [`PyLongObject`](#c.PyLongObject "PyLongObject") or its subtype.

    Added in version 3.14.

int PyLong\_IsPositive([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyLong_IsPositive "Link to this definition")
:   Check if the integer object *obj* is positive (`obj > 0`).

    If *obj* is an instance of [`PyLongObject`](#c.PyLongObject "PyLongObject") or its subtype,
    return `1` when itâs positive and `0` otherwise. Else set an
    exception and return `-1`.

    Added in version 3.14.

int PyLong\_IsNegative([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyLong_IsNegative "Link to this definition")
:   Check if the integer object *obj* is negative (`obj < 0`).

    If *obj* is an instance of [`PyLongObject`](#c.PyLongObject "PyLongObject") or its subtype,
    return `1` when itâs negative and `0` otherwise. Else set an
    exception and return `-1`.

    Added in version 3.14.

int PyLong\_IsZero([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyLong_IsZero "Link to this definition")
:   Check if the integer object *obj* is zero.

    If *obj* is an instance of [`PyLongObject`](#c.PyLongObject "PyLongObject") or its subtype,
    return `1` when itâs zero and `0` otherwise. Else set an
    exception and return `-1`.

    Added in version 3.14.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLong\_GetInfo(void)[Â¶](#c.PyLong_GetInfo "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    On success, return a read only [named tuple](../glossary.html#term-named-tuple), that holds
    information about Pythonâs internal representation of integers.
    See [`sys.int_info`](../library/sys.html#sys.int_info "sys.int_info") for description of individual fields.

    On failure, return `NULL` with an exception set.

    Added in version 3.1.

int PyUnstable\_Long\_IsCompact(const [PyLongObject](#c.PyLongObject "PyLongObject") \*op)[Â¶](#c.PyUnstable_Long_IsCompact "Link to this definition")
:   *This is [Unstable API](stable.html#unstable-c-api). It may change without warning in minor releases.*

    Return 1 if *op* is compact, 0 otherwise.

    This function makes it possible for performance-critical code to implement
    a âfast pathâ for small integers. For compact values use
    [`PyUnstable_Long_CompactValue()`](#c.PyUnstable_Long_CompactValue "PyUnstable_Long_CompactValue"); for others fall back to a
    [`PyLong_As*`](#c.PyLong_AsSize_t "PyLong_AsSize_t") function or
    [`PyLong_AsNativeBytes()`](#c.PyLong_AsNativeBytes "PyLong_AsNativeBytes").

    The speedup is expected to be negligible for most users.

    Exactly what values are considered compact is an implementation detail
    and is subject to change.

    Added in version 3.12.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyUnstable\_Long\_CompactValue(const [PyLongObject](#c.PyLongObject "PyLongObject") \*op)[Â¶](#c.PyUnstable_Long_CompactValue "Link to this definition")
:   *This is [Unstable API](stable.html#unstable-c-api). It may change without warning in minor releases.*

    If *op* is compact, as determined by [`PyUnstable_Long_IsCompact()`](#c.PyUnstable_Long_IsCompact "PyUnstable_Long_IsCompact"),
    return its value.

    Otherwise, the return value is undefined.

    Added in version 3.12.

## Export API[Â¶](#export-api "Link to this heading")

Added in version 3.14.

struct PyLongLayout[Â¶](#c.PyLongLayout "Link to this definition")
:   Layout of an array of âdigitsâ (âlimbsâ in the GMP terminology), used to
    represent absolute value for arbitrary precision integers.

    Use [`PyLong_GetNativeLayout()`](#c.PyLong_GetNativeLayout "PyLong_GetNativeLayout") to get the native layout of Python
    [`int`](../library/functions.html#int "int") objects, used internally for integers with âbig enoughâ
    absolute value.

    See also [`sys.int_info`](../library/sys.html#sys.int_info "sys.int_info") which exposes similar information in Python.

    uint8\_t bits\_per\_digit[Â¶](#c.PyLongLayout.bits_per_digit "Link to this definition")
    :   Bits per digit. For example, a 15 bit digit means that bits 0-14 contain
        meaningful information.

    uint8\_t digit\_size[Â¶](#c.PyLongLayout.digit_size "Link to this definition")
    :   Digit size in bytes. For example, a 15 bit digit will require at least 2
        bytes.

    int8\_t digits\_order[Â¶](#c.PyLongLayout.digits_order "Link to this definition")
    :   Digits order:

        * `1` for most significant digit first
        * `-1` for least significant digit first

    int8\_t digit\_endianness[Â¶](#c.PyLongLayout.digit_endianness "Link to this definition")
    :   Digit endianness:

        * `1` for most significant byte first (big endian)
        * `-1` for least significant byte first (little endian)

const [PyLongLayout](#c.PyLongLayout "PyLongLayout") \*PyLong\_GetNativeLayout(void)[Â¶](#c.PyLong_GetNativeLayout "Link to this definition")
:   Get the native layout of Python [`int`](../library/functions.html#int "int") objects.

    See the [`PyLongLayout`](#c.PyLongLayout "PyLongLayout") structure.

    The function must not be called before Python initialization nor after
    Python finalization. The returned layout is valid until Python is
    finalized. The layout is the same for all Python sub-interpreters
    in a process, and so it can be cached.

struct PyLongExport[Â¶](#c.PyLongExport "Link to this definition")
:   Export of a Python [`int`](../library/functions.html#int "int") object.

    There are two cases:

    * If [`digits`](#c.PyLongExport.digits "digits") is `NULL`, only use the [`value`](#c.PyLongExport.value "value") member.
    * If [`digits`](#c.PyLongExport.digits "digits") is not `NULL`, use [`negative`](#c.PyLongExport.negative "negative"),
      [`ndigits`](#c.PyLongExport.ndigits "ndigits") and `digits` members.

    int64\_t value[Â¶](#c.PyLongExport.value "Link to this definition")
    :   The native integer value of the exported [`int`](../library/functions.html#int "int") object.
        Only valid if [`digits`](#c.PyLongExport.digits "digits") is `NULL`.

    uint8\_t negative[Â¶](#c.PyLongExport.negative "Link to this definition")
    :   `1` if the number is negative, `0` otherwise.
        Only valid if [`digits`](#c.PyLongExport.digits "digits") is not `NULL`.

    [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") ndigits[Â¶](#c.PyLongExport.ndigits "Link to this definition")
    :   Number of digits in [`digits`](#c.PyLongExport.digits "digits") array.
        Only valid if `digits` is not `NULL`.

    const void \*digits[Â¶](#c.PyLongExport.digits "Link to this definition")
    :   Read-only array of unsigned digits. Can be `NULL`.

int PyLong\_Export([PyObject](structures.html#c.PyObject "PyObject") \*obj, [PyLongExport](#c.PyLongExport "PyLongExport") \*export\_long)[Â¶](#c.PyLong_Export "Link to this definition")
:   Export a Python [`int`](../library/functions.html#int "int") object.

    *export\_long* must point to a [`PyLongExport`](#c.PyLongExport "PyLongExport") structure allocated
    by the caller. It must not be `NULL`.

    On success, fill in *\*export\_long* and return `0`.
    On error, set an exception and return `-1`.

    [`PyLong_FreeExport()`](#c.PyLong_FreeExport "PyLong_FreeExport") must be called when the export is no longer
    needed.

    > **CPython implementation detail:** This function always succeeds if *obj* is a Python [`int`](../library/functions.html#int "int") object
    > or a subclass.

void PyLong\_FreeExport([PyLongExport](#c.PyLongExport "PyLongExport") \*export\_long)[Â¶](#c.PyLong_FreeExport "Link to this definition")
:   Release the export *export\_long* created by [`PyLong_Export()`](#c.PyLong_Export "PyLong_Export").

    **CPython implementation detail:** Calling [`PyLong_FreeExport()`](#c.PyLong_FreeExport "PyLong_FreeExport") is optional if *export\_long->digits*
    is `NULL`.

## PyLongWriter API[Â¶](#pylongwriter-api "Link to this heading")

The [`PyLongWriter`](#c.PyLongWriter "PyLongWriter") API can be used to import an integer.

Added in version 3.14.

struct PyLongWriter[Â¶](#c.PyLongWriter "Link to this definition")
:   A Python [`int`](../library/functions.html#int "int") writer instance.

    The instance must be destroyed by [`PyLongWriter_Finish()`](#c.PyLongWriter_Finish "PyLongWriter_Finish") or
    [`PyLongWriter_Discard()`](#c.PyLongWriter_Discard "PyLongWriter_Discard").

[PyLongWriter](#c.PyLongWriter "PyLongWriter") \*PyLongWriter\_Create(int negative, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") ndigits, void \*\*digits)[Â¶](#c.PyLongWriter_Create "Link to this definition")
:   Create a [`PyLongWriter`](#c.PyLongWriter "PyLongWriter").

    On success, allocate *\*digits* and return a writer.
    On error, set an exception and return `NULL`.

    *negative* is `1` if the number is negative, or `0` otherwise.

    *ndigits* is the number of digits in the *digits* array. It must be
    greater than 0.

    *digits* must not be NULL.

    After a successful call to this function, the caller should fill in the
    array of digits *digits* and then call [`PyLongWriter_Finish()`](#c.PyLongWriter_Finish "PyLongWriter_Finish") to get
    a Python [`int`](../library/functions.html#int "int").
    The layout of *digits* is described by [`PyLong_GetNativeLayout()`](#c.PyLong_GetNativeLayout "PyLong_GetNativeLayout").

    Digits must be in the range [`0`; `(1 << bits_per_digit) - 1`]
    (where the [`bits_per_digit`](#c.PyLongLayout.bits_per_digit "PyLongLayout.bits_per_digit") is the number of bits
    per digit).
    Any unused most significant digits must be set to `0`.

    Alternately, call [`PyLongWriter_Discard()`](#c.PyLongWriter_Discard "PyLongWriter_Discard") to destroy the writer
    instance without creating an [`int`](../library/functions.html#int "int") object.

[PyObject](structures.html#c.PyObject "PyObject") \*PyLongWriter\_Finish([PyLongWriter](#c.PyLongWriter "PyLongWriter") \*writer)[Â¶](#c.PyLongWriter_Finish "Link to this definition")
:   *Return value: New reference.*

    Finish a [`PyLongWriter`](#c.PyLongWriter "PyLongWriter") created by [`PyLongWriter_Create()`](#c.PyLongWriter_Create "PyLongWriter_Create").

    On success, return a Python [`int`](../library/functions.html#int "int") object.
    On error, set an exception and return `NULL`.

    The function takes care of normalizing the digits and converts the object
    to a compact integer if needed.

    The writer instance and the *digits* array are invalid after the call.

void PyLongWriter\_Discard([PyLongWriter](#c.PyLongWriter "PyLongWriter") \*writer)[Â¶](#c.PyLongWriter_Discard "Link to this definition")
:   Discard a [`PyLongWriter`](#c.PyLongWriter "PyLongWriter") created by [`PyLongWriter_Create()`](#c.PyLongWriter_Create "PyLongWriter_Create").

    If *writer* is `NULL`, no operation is performed.

    The writer instance and the *digits* array are invalid after the call.

## Deprecated API[Â¶](#deprecated-api "Link to this heading")

These macros are [soft deprecated](../glossary.html#term-soft-deprecated). They describe parameters
of the internal representation of [`PyLongObject`](#c.PyLongObject "PyLongObject") instances.

Use [`PyLong_GetNativeLayout()`](#c.PyLong_GetNativeLayout "PyLong_GetNativeLayout") instead, along with [`PyLong_Export()`](#c.PyLong_Export "PyLong_Export")
to read integer data or [`PyLongWriter`](#c.PyLongWriter "PyLongWriter") to write it.
These currently use the same layout, but are designed to continue working correctly
even if CPythonâs internal integer representation changes.

PyLong\_SHIFT[Â¶](#c.PyLong_SHIFT "Link to this definition")
:   This is equivalent to [`bits_per_digit`](#c.PyLongLayout.bits_per_digit "PyLongLayout.bits_per_digit") in
    the output of [`PyLong_GetNativeLayout()`](#c.PyLong_GetNativeLayout "PyLong_GetNativeLayout").

PyLong\_BASE[Â¶](#c.PyLong_BASE "Link to this definition")
:   This is currently equivalent to 1 << [PyLong\_SHIFT](#c.PyLong_SHIFT "PyLong_SHIFT").

PyLong\_MASK[Â¶](#c.PyLong_MASK "Link to this definition")
:   This is currently equivalent to (1 << [PyLong\_SHIFT](#c.PyLong_SHIFT "PyLong_SHIFT")) - 1
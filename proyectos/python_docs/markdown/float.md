# Floating-Point Objects[Â¶](#floating-point-objects "Link to this heading")

type PyFloatObject[Â¶](#c.PyFloatObject "Link to this definition")
:   This subtype of [`PyObject`](structures.html#c.PyObject "PyObject") represents a Python floating-point object.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyFloat\_Type[Â¶](#c.PyFloat_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") represents the Python floating-point
    type. This is the same object as [`float`](../library/functions.html#float "float") in the Python layer.

int PyFloat\_Check([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyFloat_Check "Link to this definition")
:   Return true if its argument is a [`PyFloatObject`](#c.PyFloatObject "PyFloatObject") or a subtype of
    `PyFloatObject`. This function always succeeds.

int PyFloat\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*p)[Â¶](#c.PyFloat_CheckExact "Link to this definition")
:   Return true if its argument is a [`PyFloatObject`](#c.PyFloatObject "PyFloatObject"), but not a subtype of
    `PyFloatObject`. This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFloat\_FromString([PyObject](structures.html#c.PyObject "PyObject") \*str)[Â¶](#c.PyFloat_FromString "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Create a [`PyFloatObject`](#c.PyFloatObject "PyFloatObject") object based on the string value in *str*, or
    `NULL` on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFloat\_FromDouble(double v)[Â¶](#c.PyFloat_FromDouble "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Create a [`PyFloatObject`](#c.PyFloatObject "PyFloatObject") object from *v*, or `NULL` on failure.

double PyFloat\_AsDouble([PyObject](structures.html#c.PyObject "PyObject") \*pyfloat)[Â¶](#c.PyFloat_AsDouble "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a C double representation of the contents of *pyfloat*. If
    *pyfloat* is not a Python floating-point object but has a [`__float__()`](../reference/datamodel.html#object.__float__ "object.__float__")
    method, this method will first be called to convert *pyfloat* into a float.
    If `__float__()` is not defined then it falls back to [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__").
    This method returns `-1.0` upon failure, so one should call
    [`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") to check for errors.

    Changed in version 3.8: Use [`__index__()`](../reference/datamodel.html#object.__index__ "object.__index__") if available.

double PyFloat\_AS\_DOUBLE([PyObject](structures.html#c.PyObject "PyObject") \*pyfloat)[Â¶](#c.PyFloat_AS_DOUBLE "Link to this definition")
:   Return a C double representation of the contents of *pyfloat*, but
    without error checking.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFloat\_GetInfo(void)[Â¶](#c.PyFloat_GetInfo "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a structseq instance which contains information about the
    precision, minimum and maximum values of a float. Itâs a thin wrapper
    around the header file `float.h`.

double PyFloat\_GetMax()[Â¶](#c.PyFloat_GetMax "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the maximum representable finite float *DBL\_MAX* as C double.

double PyFloat\_GetMin()[Â¶](#c.PyFloat_GetMin "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the minimum normalized positive float *DBL\_MIN* as C double.

Py\_INFINITY[Â¶](#c.Py_INFINITY "Link to this definition")
:   This macro expands to a constant expression of type double, that
    represents the positive infinity.

    On most platforms, this is equivalent to the `INFINITY` macro from
    the C11 standard `<math.h>` header.

Py\_NAN[Â¶](#c.Py_NAN "Link to this definition")
:   This macro expands to a constant expression of type double, that
    represents a quiet not-a-number (qNaN) value.

    On most platforms, this is equivalent to the `NAN` macro from
    the C11 standard `<math.h>` header.

Py\_HUGE\_VAL[Â¶](#c.Py_HUGE_VAL "Link to this definition")
:   Equivalent to `INFINITY`.

    Deprecated since version 3.14: The macro is [soft deprecated](../glossary.html#term-soft-deprecated).

Py\_MATH\_E[Â¶](#c.Py_MATH_E "Link to this definition")
:   The definition (accurate for a double type) of the [`math.e`](../library/math.html#math.e "math.e") constant.

Py\_MATH\_El[Â¶](#c.Py_MATH_El "Link to this definition")
:   High precision (long double) definition of [`e`](../library/math.html#math.e "math.e") constant.

Py\_MATH\_PI[Â¶](#c.Py_MATH_PI "Link to this definition")
:   The definition (accurate for a double type) of the [`math.pi`](../library/math.html#math.pi "math.pi") constant.

Py\_MATH\_PIl[Â¶](#c.Py_MATH_PIl "Link to this definition")
:   High precision (long double) definition of [`pi`](../library/math.html#math.pi "math.pi") constant.

Py\_MATH\_TAU[Â¶](#c.Py_MATH_TAU "Link to this definition")
:   The definition (accurate for a double type) of the [`math.tau`](../library/math.html#math.tau "math.tau") constant.

    Added in version 3.6.

Py\_RETURN\_NAN[Â¶](#c.Py_RETURN_NAN "Link to this definition")
:   Return [`math.nan`](../library/math.html#math.nan "math.nan") from a function.

    On most platforms, this is equivalent to `return PyFloat_FromDouble(NAN)`.

Py\_RETURN\_INF(sign)[Â¶](#c.Py_RETURN_INF "Link to this definition")
:   Return [`math.inf`](../library/math.html#math.inf "math.inf") or `-math.inf` from a function,
    depending on the sign of *sign*.

    On most platforms, this is equivalent to the following:

    ```
    return PyFloat_FromDouble(copysign(INFINITY, sign));
    ```

Py\_IS\_FINITE(X)[Â¶](#c.Py_IS_FINITE "Link to this definition")
:   Return `1` if the given floating-point number *X* is finite,
    that is, it is normal, subnormal or zero, but not infinite or NaN.
    Return `0` otherwise.

    Deprecated since version 3.14: The macro is [soft deprecated](../glossary.html#term-soft-deprecated). Use `isfinite` instead.

Py\_IS\_INFINITY(X)[Â¶](#c.Py_IS_INFINITY "Link to this definition")
:   Return `1` if the given floating-point number *X* is positive or negative
    infinity. Return `0` otherwise.

    Deprecated since version 3.14: The macro is [soft deprecated](../glossary.html#term-soft-deprecated). Use `isinf` instead.

Py\_IS\_NAN(X)[Â¶](#c.Py_IS_NAN "Link to this definition")
:   Return `1` if the given floating-point number *X* is a not-a-number (NaN)
    value. Return `0` otherwise.

    Deprecated since version 3.14: The macro is [soft deprecated](../glossary.html#term-soft-deprecated). Use `isnan` instead.

## Pack and Unpack functions[Â¶](#pack-and-unpack-functions "Link to this heading")

The pack and unpack functions provide an efficient platform-independent way to
store floating-point values as byte strings. The Pack routines produce a bytes
string from a C double, and the Unpack routines produce a C
double from such a bytes string. The suffix (2, 4 or 8) specifies the
number of bytes in the bytes string.

On platforms that appear to use IEEE 754 formats these functions work by
copying bits. On other platforms, the 2-byte format is identical to the IEEE
754 binary16 half-precision format, the 4-byte format (32-bit) is identical to
the IEEE 754 binary32 single precision format, and the 8-byte format to the
IEEE 754 binary64 double precision format, although the packing of INFs and
NaNs (if such things exist on the platform) isnât handled correctly, and
attempting to unpack a bytes string containing an IEEE INF or NaN will raise an
exception.

Note that NaN type may not be preserved on IEEE platforms (signaling NaNs become
quiet NaNs), for example on x86 systems in 32-bit mode.

On non-IEEE platforms with more precision, or larger dynamic range, than IEEE
754 supports, not all values can be packed; on non-IEEE platforms with less
precision, or smaller dynamic range, not all values can be unpacked. What
happens in such cases is partly accidental (alas).

Added in version 3.11.

### Pack functions[Â¶](#pack-functions "Link to this heading")

The pack routines write 2, 4 or 8 bytes, starting at *p*. *le* is an
int argument, non-zero if you want the bytes string in little-endian
format (exponent last, at `p+1`, `p+3`, or `p+6` and `p+7`), zero if you
want big-endian format (exponent first, at *p*). The `PY_BIG_ENDIAN`
constant can be used to use the native endian: it is equal to `1` on big
endian processor, or `0` on little endian processor.

Return value: `0` if all is OK, `-1` if error (and an exception is set,
most likely [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError")).

There are two problems on non-IEEE platforms:

* What this does is undefined if *x* is a NaN or infinity.
* `-0.0` and `+0.0` produce the same bytes string.

int PyFloat\_Pack2(double x, char \*p, int le)[Â¶](#c.PyFloat_Pack2 "Link to this definition")
:   Pack a C double as the IEEE 754 binary16 half-precision format.

int PyFloat\_Pack4(double x, char \*p, int le)[Â¶](#c.PyFloat_Pack4 "Link to this definition")
:   Pack a C double as the IEEE 754 binary32 single precision format.

int PyFloat\_Pack8(double x, char \*p, int le)[Â¶](#c.PyFloat_Pack8 "Link to this definition")
:   Pack a C double as the IEEE 754 binary64 double precision format.

### Unpack functions[Â¶](#unpack-functions "Link to this heading")

The unpack routines read 2, 4 or 8 bytes, starting at *p*. *le* is an
int argument, non-zero if the bytes string is in little-endian format
(exponent last, at `p+1`, `p+3` or `p+6` and `p+7`), zero if big-endian
(exponent first, at *p*). The `PY_BIG_ENDIAN` constant can be used to
use the native endian: it is equal to `1` on big endian processor, or `0`
on little endian processor.

Return value: The unpacked double. On error, this is `-1.0` and
[`PyErr_Occurred()`](exceptions.html#c.PyErr_Occurred "PyErr_Occurred") is true (and an exception is set, most likely
[`OverflowError`](../library/exceptions.html#OverflowError "OverflowError")).

Note that on a non-IEEE platform this will refuse to unpack a bytes string that
represents a NaN or infinity.

double PyFloat\_Unpack2(const char \*p, int le)[Â¶](#c.PyFloat_Unpack2 "Link to this definition")
:   Unpack the IEEE 754 binary16 half-precision format as a C double.

double PyFloat\_Unpack4(const char \*p, int le)[Â¶](#c.PyFloat_Unpack4 "Link to this definition")
:   Unpack the IEEE 754 binary32 single precision format as a C double.

double PyFloat\_Unpack8(const char \*p, int le)[Â¶](#c.PyFloat_Unpack8 "Link to this definition")
:   Unpack the IEEE 754 binary64 double precision format as a C double.
# Number Protocol[Â¶](#number-protocol "Link to this heading")

int PyNumber\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyNumber_Check "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Returns `1` if the object *o* provides numeric protocols, and false otherwise.
    This function always succeeds.

    Changed in version 3.8: Returns `1` if *o* is an index integer.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Add([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_Add "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the result of adding *o1* and *o2*, or `NULL` on failure. This is the
    equivalent of the Python expression `o1 + o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Subtract([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_Subtract "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the result of subtracting *o2* from *o1*, or `NULL` on failure. This is
    the equivalent of the Python expression `o1 - o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Multiply([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_Multiply "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the result of multiplying *o1* and *o2*, or `NULL` on failure. This is
    the equivalent of the Python expression `o1 * o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_MatrixMultiply([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_MatrixMultiply "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.7.*

    Returns the result of matrix multiplication on *o1* and *o2*, or `NULL` on
    failure. This is the equivalent of the Python expression `o1 @ o2`.

    Added in version 3.5.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_FloorDivide([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_FloorDivide "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return the floor of *o1* divided by *o2*, or `NULL` on failure. This is
    the equivalent of the Python expression `o1 // o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_TrueDivide([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_TrueDivide "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a reasonable approximation for the mathematical value of *o1* divided by
    *o2*, or `NULL` on failure. The return value is âapproximateâ because binary
    floating-point numbers are approximate; it is not possible to represent all real
    numbers in base two. This function can return a floating-point value when
    passed two integers. This is the equivalent of the Python expression `o1 / o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Remainder([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_Remainder "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the remainder of dividing *o1* by *o2*, or `NULL` on failure. This is
    the equivalent of the Python expression `o1 % o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Divmod([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_Divmod "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    See the built-in function [`divmod()`](../library/functions.html#divmod "divmod"). Returns `NULL` on failure. This is
    the equivalent of the Python expression `divmod(o1, o2)`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Power([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2, [PyObject](structures.html#c.PyObject "PyObject") \*o3)[Â¶](#c.PyNumber_Power "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    See the built-in function [`pow()`](../library/functions.html#pow "pow"). Returns `NULL` on failure. This is the
    equivalent of the Python expression `pow(o1, o2, o3)`, where *o3* is optional.
    If *o3* is to be ignored, pass [`Py_None`](none.html#c.Py_None "Py_None") in its place (passing `NULL` for
    *o3* would cause an illegal memory access).

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Negative([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyNumber_Negative "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the negation of *o* on success, or `NULL` on failure. This is the
    equivalent of the Python expression `-o`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Positive([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyNumber_Positive "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns *o* on success, or `NULL` on failure. This is the equivalent of the
    Python expression `+o`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Absolute([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyNumber_Absolute "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the absolute value of *o*, or `NULL` on failure. This is the equivalent
    of the Python expression `abs(o)`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Invert([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyNumber_Invert "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the bitwise negation of *o* on success, or `NULL` on failure. This is
    the equivalent of the Python expression `~o`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Lshift([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_Lshift "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the result of left shifting *o1* by *o2* on success, or `NULL` on
    failure. This is the equivalent of the Python expression `o1 << o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Rshift([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_Rshift "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the result of right shifting *o1* by *o2* on success, or `NULL` on
    failure. This is the equivalent of the Python expression `o1 >> o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_And([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_And "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the âbitwise andâ of *o1* and *o2* on success and `NULL` on failure.
    This is the equivalent of the Python expression `o1 & o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Xor([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_Xor "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the âbitwise exclusive orâ of *o1* by *o2* on success, or `NULL` on
    failure. This is the equivalent of the Python expression `o1 ^ o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Or([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_Or "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the âbitwise orâ of *o1* and *o2* on success, or `NULL` on failure.
    This is the equivalent of the Python expression `o1 | o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlaceAdd([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_InPlaceAdd "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the result of adding *o1* and *o2*, or `NULL` on failure. The operation
    is done *in-place* when *o1* supports it. This is the equivalent of the Python
    statement `o1 += o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlaceSubtract([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_InPlaceSubtract "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the result of subtracting *o2* from *o1*, or `NULL` on failure. The
    operation is done *in-place* when *o1* supports it. This is the equivalent of
    the Python statement `o1 -= o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlaceMultiply([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_InPlaceMultiply "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the result of multiplying *o1* and *o2*, or `NULL` on failure. The
    operation is done *in-place* when *o1* supports it. This is the equivalent of
    the Python statement `o1 *= o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlaceMatrixMultiply([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_InPlaceMatrixMultiply "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.7.*

    Returns the result of matrix multiplication on *o1* and *o2*, or `NULL` on
    failure. The operation is done *in-place* when *o1* supports it. This is
    the equivalent of the Python statement `o1 @= o2`.

    Added in version 3.5.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlaceFloorDivide([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_InPlaceFloorDivide "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the mathematical floor of dividing *o1* by *o2*, or `NULL` on failure.
    The operation is done *in-place* when *o1* supports it. This is the equivalent
    of the Python statement `o1 //= o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlaceTrueDivide([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_InPlaceTrueDivide "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return a reasonable approximation for the mathematical value of *o1* divided by
    *o2*, or `NULL` on failure. The return value is âapproximateâ because binary
    floating-point numbers are approximate; it is not possible to represent all real
    numbers in base two. This function can return a floating-point value when
    passed two integers. The operation is done *in-place* when *o1* supports it.
    This is the equivalent of the Python statement `o1 /= o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlaceRemainder([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_InPlaceRemainder "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the remainder of dividing *o1* by *o2*, or `NULL` on failure. The
    operation is done *in-place* when *o1* supports it. This is the equivalent of
    the Python statement `o1 %= o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlacePower([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2, [PyObject](structures.html#c.PyObject "PyObject") \*o3)[Â¶](#c.PyNumber_InPlacePower "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    See the built-in function [`pow()`](../library/functions.html#pow "pow"). Returns `NULL` on failure. The operation
    is done *in-place* when *o1* supports it. This is the equivalent of the Python
    statement `o1 **= o2` when o3 is [`Py_None`](none.html#c.Py_None "Py_None"), or an in-place variant of
    `pow(o1, o2, o3)` otherwise. If *o3* is to be ignored, pass `Py_None`
    in its place (passing `NULL` for *o3* would cause an illegal memory access).

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlaceLshift([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_InPlaceLshift "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the result of left shifting *o1* by *o2* on success, or `NULL` on
    failure. The operation is done *in-place* when *o1* supports it. This is the
    equivalent of the Python statement `o1 <<= o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlaceRshift([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_InPlaceRshift "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the result of right shifting *o1* by *o2* on success, or `NULL` on
    failure. The operation is done *in-place* when *o1* supports it. This is the
    equivalent of the Python statement `o1 >>= o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlaceAnd([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_InPlaceAnd "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the âbitwise andâ of *o1* and *o2* on success and `NULL` on failure. The
    operation is done *in-place* when *o1* supports it. This is the equivalent of
    the Python statement `o1 &= o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlaceXor([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_InPlaceXor "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the âbitwise exclusive orâ of *o1* by *o2* on success, or `NULL` on
    failure. The operation is done *in-place* when *o1* supports it. This is the
    equivalent of the Python statement `o1 ^= o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_InPlaceOr([PyObject](structures.html#c.PyObject "PyObject") \*o1, [PyObject](structures.html#c.PyObject "PyObject") \*o2)[Â¶](#c.PyNumber_InPlaceOr "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the âbitwise orâ of *o1* and *o2* on success, or `NULL` on failure. The
    operation is done *in-place* when *o1* supports it. This is the equivalent of
    the Python statement `o1 |= o2`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Long([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyNumber_Long "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the *o* converted to an integer object on success, or `NULL` on
    failure. This is the equivalent of the Python expression `int(o)`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Float([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyNumber_Float "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the *o* converted to a float object on success, or `NULL` on failure.
    This is the equivalent of the Python expression `float(o)`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_Index([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyNumber_Index "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the *o* converted to a Python int on success or `NULL` with a
    [`TypeError`](../library/exceptions.html#TypeError "TypeError") exception raised on failure.

    Changed in version 3.10: The result always has exact type [`int`](../library/functions.html#int "int"). Previously, the result
    could have been an instance of a subclass of `int`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyNumber\_ToBase([PyObject](structures.html#c.PyObject "PyObject") \*n, int base)[Â¶](#c.PyNumber_ToBase "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Returns the integer *n* converted to base *base* as a string. The *base*
    argument must be one of 2, 8, 10, or 16. For base 2, 8, or 16, the
    returned string is prefixed with a base marker of `'0b'`, `'0o'`, or
    `'0x'`, respectively. If *n* is not a Python int, it is converted with
    [`PyNumber_Index()`](#c.PyNumber_Index "PyNumber_Index") first.

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyNumber\_AsSsize\_t([PyObject](structures.html#c.PyObject "PyObject") \*o, [PyObject](structures.html#c.PyObject "PyObject") \*exc)[Â¶](#c.PyNumber_AsSsize_t "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Returns *o* converted to a [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") value if *o* can be interpreted as an
    integer. If the call fails, an exception is raised and `-1` is returned.

    If *o* can be converted to a Python int but the attempt to
    convert to a [`Py_ssize_t`](intro.html#c.Py_ssize_t "Py_ssize_t") value would raise an [`OverflowError`](../library/exceptions.html#OverflowError "OverflowError"), then the
    *exc* argument is the type of exception that will be raised (usually
    [`IndexError`](../library/exceptions.html#IndexError "IndexError") or `OverflowError`). If *exc* is `NULL`, then the
    exception is cleared and the value is clipped to `PY_SSIZE_T_MIN` for a negative
    integer or `PY_SSIZE_T_MAX` for a positive integer.

int PyIndex\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyIndex_Check "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.8.*

    Returns `1` if *o* is an index integer (has the `nb_index` slot of the
    `tp_as_number` structure filled in), and `0` otherwise.
    This function always succeeds.
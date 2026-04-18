# Boolean Objects[Â¶](#boolean-objects "Link to this heading")

Booleans in Python are implemented as a subclass of integers. There are only
two booleans, [`Py_False`](#c.Py_False "Py_False") and [`Py_True`](#c.Py_True "Py_True"). As such, the normal
creation and deletion functions donât apply to booleans. The following macros
are available, however.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyBool\_Type[Â¶](#c.PyBool_Type "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    This instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") represents the Python boolean type; it
    is the same object as [`bool`](../library/functions.html#bool "bool") in the Python layer.

int PyBool\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyBool_Check "Link to this definition")
:   Return true if *o* is of type [`PyBool_Type`](#c.PyBool_Type "PyBool_Type"). This function always
    succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*Py\_False[Â¶](#c.Py_False "Link to this definition")
:   The Python `False` object. This object has no methods and is
    [immortal](../glossary.html#term-immortal).

    Changed in version 3.12: [`Py_False`](#c.Py_False "Py_False") is [immortal](../glossary.html#term-immortal).

[PyObject](structures.html#c.PyObject "PyObject") \*Py\_True[Â¶](#c.Py_True "Link to this definition")
:   The Python `True` object. This object has no methods and is
    [immortal](../glossary.html#term-immortal).

    Changed in version 3.12: [`Py_True`](#c.Py_True "Py_True") is [immortal](../glossary.html#term-immortal).

Py\_RETURN\_FALSE[Â¶](#c.Py_RETURN_FALSE "Link to this definition")
:   Return [`Py_False`](#c.Py_False "Py_False") from a function.

Py\_RETURN\_TRUE[Â¶](#c.Py_RETURN_TRUE "Link to this definition")
:   Return [`Py_True`](#c.Py_True "Py_True") from a function.

[PyObject](structures.html#c.PyObject "PyObject") \*PyBool\_FromLong(long v)[Â¶](#c.PyBool_FromLong "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return [`Py_True`](#c.Py_True "Py_True") or [`Py_False`](#c.Py_False "Py_False"), depending on the truth value of *v*.
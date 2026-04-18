# The `None` Object[Â¶](#the-none-object "Link to this heading")

Note that the [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") for `None` is not directly exposed in the
Python/C API. Since `None` is a singleton, testing for object identity (using
`==` in C) is sufficient. There is no `PyNone_Check()` function for the
same reason.

[PyObject](structures.html#c.PyObject "PyObject") \*Py\_None[Â¶](#c.Py_None "Link to this definition")
:   The Python `None` object, denoting lack of value. This object has no methods
    and is [immortal](../glossary.html#term-immortal).

    Changed in version 3.12: [`Py_None`](#c.Py_None "Py_None") is [immortal](../glossary.html#term-immortal).

Py\_RETURN\_NONE[Â¶](#c.Py_RETURN_NONE "Link to this definition")
:   Return [`Py_None`](#c.Py_None "Py_None") from a function.
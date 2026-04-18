# Coroutine Objects[Â¶](#coroutine-objects "Link to this heading")

Added in version 3.5.

Coroutine objects are what functions declared with an `async` keyword
return.

type PyCoroObject[Â¶](#c.PyCoroObject "Link to this definition")
:   The C structure used for coroutine objects.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyCoro\_Type[Â¶](#c.PyCoro_Type "Link to this definition")
:   The type object corresponding to coroutine objects.

int PyCoro\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*ob)[Â¶](#c.PyCoro_CheckExact "Link to this definition")
:   Return true if *ob*âs type is [`PyCoro_Type`](#c.PyCoro_Type "PyCoro_Type"); *ob* must not be `NULL`.
    This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyCoro\_New([PyFrameObject](frame.html#c.PyFrameObject "PyFrameObject") \*frame, [PyObject](structures.html#c.PyObject "PyObject") \*name, [PyObject](structures.html#c.PyObject "PyObject") \*qualname)[Â¶](#c.PyCoro_New "Link to this definition")
:   *Return value: New reference.*

    Create and return a new coroutine object based on the *frame* object,
    with `__name__` and `__qualname__` set to *name* and *qualname*.
    A reference to *frame* is stolen by this function. The *frame* argument
    must not be `NULL`.
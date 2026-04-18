# Generator Objects[Â¶](#generator-objects "Link to this heading")

Generator objects are what Python uses to implement generator iterators. They
are normally created by iterating over a function that yields values, rather
than explicitly calling [`PyGen_New()`](#c.PyGen_New "PyGen_New") or [`PyGen_NewWithQualName()`](#c.PyGen_NewWithQualName "PyGen_NewWithQualName").

type PyGenObject[Â¶](#c.PyGenObject "Link to this definition")
:   The C structure used for generator objects.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyGen\_Type[Â¶](#c.PyGen_Type "Link to this definition")
:   The type object corresponding to generator objects.

int PyGen\_Check([PyObject](structures.html#c.PyObject "PyObject") \*ob)[Â¶](#c.PyGen_Check "Link to this definition")
:   Return true if *ob* is a generator object; *ob* must not be `NULL`. This
    function always succeeds.

int PyGen\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*ob)[Â¶](#c.PyGen_CheckExact "Link to this definition")
:   Return true if *ob*âs type is [`PyGen_Type`](#c.PyGen_Type "PyGen_Type"); *ob* must not be
    `NULL`. This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyGen\_New([PyFrameObject](frame.html#c.PyFrameObject "PyFrameObject") \*frame)[Â¶](#c.PyGen_New "Link to this definition")
:   *Return value: New reference.*

    Create and return a new generator object based on the *frame* object.
    A reference to *frame* is stolen by this function. The argument must not be
    `NULL`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyGen\_NewWithQualName([PyFrameObject](frame.html#c.PyFrameObject "PyFrameObject") \*frame, [PyObject](structures.html#c.PyObject "PyObject") \*name, [PyObject](structures.html#c.PyObject "PyObject") \*qualname)[Â¶](#c.PyGen_NewWithQualName "Link to this definition")
:   *Return value: New reference.*

    Create and return a new generator object based on the *frame* object,
    with `__name__` and `__qualname__` set to *name* and *qualname*.
    A reference to *frame* is stolen by this function. The *frame* argument
    must not be `NULL`.

[PyCodeObject](code.html#c.PyCodeObject "PyCodeObject") \*PyGen\_GetCode([PyGenObject](#c.PyGenObject "PyGenObject") \*gen)[Â¶](#c.PyGen_GetCode "Link to this definition")
:   Return a new [strong reference](../glossary.html#term-strong-reference) to the code object wrapped by *gen*.
    This function always succeeds.

## Asynchronous Generator Objects[Â¶](#asynchronous-generator-objects "Link to this heading")

See also

[**PEP 525**](https://peps.python.org/pep-0525/)

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyAsyncGen\_Type[Â¶](#c.PyAsyncGen_Type "Link to this definition")
:   The type object corresponding to asynchronous generator objects. This is
    available as [`types.AsyncGeneratorType`](../library/types.html#types.AsyncGeneratorType "types.AsyncGeneratorType") in the Python layer.

    Added in version 3.6.

[PyObject](structures.html#c.PyObject "PyObject") \*PyAsyncGen\_New([PyFrameObject](frame.html#c.PyFrameObject "PyFrameObject") \*frame, [PyObject](structures.html#c.PyObject "PyObject") \*name, [PyObject](structures.html#c.PyObject "PyObject") \*qualname)[Â¶](#c.PyAsyncGen_New "Link to this definition")
:   Create a new asynchronous generator wrapping *frame*, with `__name__` and
    `__qualname__` set to *name* and *qualname*. *frame* is stolen by this
    function and must not be `NULL`.

    On success, this function returns a [strong reference](../glossary.html#term-strong-reference) to the
    new asynchronous generator. On failure, this function returns `NULL`
    with an exception set.

    Added in version 3.6.

int PyAsyncGen\_CheckExact([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyAsyncGen_CheckExact "Link to this definition")
:   Return true if *op* is an asynchronous generator object, false otherwise.
    This function always succeeds.

    Added in version 3.6.

## Deprecated API[Â¶](#deprecated-api "Link to this heading")

PyAsyncGenASend\_CheckExact(op)[Â¶](#c.PyAsyncGenASend_CheckExact "Link to this definition")
:   This is a [soft deprecated](../glossary.html#term-soft-deprecated) API that was included in Pythonâs C API
    by mistake.

    It is solely here for completeness; do not use this API.
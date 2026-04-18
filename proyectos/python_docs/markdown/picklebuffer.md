# Pickle buffer objects[Â¶](#pickle-buffer-objects "Link to this heading")

Added in version 3.8.

A [`pickle.PickleBuffer`](../library/pickle.html#pickle.PickleBuffer "pickle.PickleBuffer") object wraps a [buffer-providing object](buffer.html#bufferobjects) for out-of-band data transfer with the [`pickle`](../library/pickle.html#module-pickle "pickle: Convert Python objects to streams of bytes and back.") module.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyPickleBuffer\_Type[Â¶](#c.PyPickleBuffer_Type "Link to this definition")
:   This instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") represents the Python pickle buffer type.
    This is the same object as [`pickle.PickleBuffer`](../library/pickle.html#pickle.PickleBuffer "pickle.PickleBuffer") in the Python layer.

int PyPickleBuffer\_Check([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyPickleBuffer_Check "Link to this definition")
:   Return true if *op* is a pickle buffer instance.
    This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyPickleBuffer\_FromObject([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyPickleBuffer_FromObject "Link to this definition")
:   Create a pickle buffer from the object *obj*.

    This function will fail if *obj* doesnât support the [buffer protocol](buffer.html#bufferobjects).

    On success, return a new pickle buffer instance.
    On failure, set an exception and return `NULL`.

    Analogous to calling [`pickle.PickleBuffer`](../library/pickle.html#pickle.PickleBuffer "pickle.PickleBuffer") with *obj* in Python.

const [Py\_buffer](buffer.html#c.Py_buffer "Py_buffer") \*PyPickleBuffer\_GetBuffer([PyObject](structures.html#c.PyObject "PyObject") \*picklebuf)[Â¶](#c.PyPickleBuffer_GetBuffer "Link to this definition")
:   Get a pointer to the underlying [`Py_buffer`](buffer.html#c.Py_buffer "Py_buffer") that the pickle buffer wraps.

    The returned pointer is valid as long as *picklebuf* is alive and has not been
    released. The caller must not modify or free the returned [`Py_buffer`](buffer.html#c.Py_buffer "Py_buffer").
    If the pickle buffer has been released, raise [`ValueError`](../library/exceptions.html#ValueError "ValueError").

    On success, return a pointer to the buffer view.
    On failure, set an exception and return `NULL`.

int PyPickleBuffer\_Release([PyObject](structures.html#c.PyObject "PyObject") \*picklebuf)[Â¶](#c.PyPickleBuffer_Release "Link to this definition")
:   Release the underlying buffer held by the pickle buffer.

    Return `0` on success. On failure, set an exception and return `-1`.

    Analogous to calling [`pickle.PickleBuffer.release()`](../library/pickle.html#pickle.PickleBuffer.release "pickle.PickleBuffer.release") in Python.
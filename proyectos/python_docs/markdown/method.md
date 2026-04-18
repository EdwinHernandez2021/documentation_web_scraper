# Instance Method Objects[Â¶](#instance-method-objects "Link to this heading")

An instance method is a wrapper for a [`PyCFunction`](structures.html#c.PyCFunction "PyCFunction") and the new way
to bind a `PyCFunction` to a class object. It replaces the former call
`PyMethod_New(func, NULL, class)`.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyInstanceMethod\_Type[Â¶](#c.PyInstanceMethod_Type "Link to this definition")
:   This instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") represents the Python instance
    method type. It is not exposed to Python programs.

int PyInstanceMethod\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyInstanceMethod_Check "Link to this definition")
:   Return true if *o* is an instance method object (has type
    [`PyInstanceMethod_Type`](#c.PyInstanceMethod_Type "PyInstanceMethod_Type")). The parameter must not be `NULL`.
    This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyInstanceMethod\_New([PyObject](structures.html#c.PyObject "PyObject") \*func)[Â¶](#c.PyInstanceMethod_New "Link to this definition")
:   *Return value: New reference.*

    Return a new instance method object, with *func* being any callable object.
    *func* is the function that will be called when the instance method is
    called.

[PyObject](structures.html#c.PyObject "PyObject") \*PyInstanceMethod\_Function([PyObject](structures.html#c.PyObject "PyObject") \*im)[Â¶](#c.PyInstanceMethod_Function "Link to this definition")
:   *Return value: Borrowed reference.*

    Return the function object associated with the instance method *im*.

[PyObject](structures.html#c.PyObject "PyObject") \*PyInstanceMethod\_GET\_FUNCTION([PyObject](structures.html#c.PyObject "PyObject") \*im)[Â¶](#c.PyInstanceMethod_GET_FUNCTION "Link to this definition")
:   *Return value: Borrowed reference.*

    Macro version of [`PyInstanceMethod_Function()`](#c.PyInstanceMethod_Function "PyInstanceMethod_Function") which avoids error checking.

# Method Objects[Â¶](#method-objects "Link to this heading")

Methods are bound function objects. Methods are always bound to an instance of
a user-defined class. Unbound methods (methods bound to a class object) are
no longer available.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyMethod\_Type[Â¶](#c.PyMethod_Type "Link to this definition")
:   This instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") represents the Python method type. This
    is exposed to Python programs as `types.MethodType`.

int PyMethod\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyMethod_Check "Link to this definition")
:   Return true if *o* is a method object (has type [`PyMethod_Type`](#c.PyMethod_Type "PyMethod_Type")). The
    parameter must not be `NULL`. This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyMethod\_New([PyObject](structures.html#c.PyObject "PyObject") \*func, [PyObject](structures.html#c.PyObject "PyObject") \*self)[Â¶](#c.PyMethod_New "Link to this definition")
:   *Return value: New reference.*

    Return a new method object, with *func* being any callable object and *self*
    the instance the method should be bound. *func* is the function that will
    be called when the method is called. *self* must not be `NULL`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyMethod\_Function([PyObject](structures.html#c.PyObject "PyObject") \*meth)[Â¶](#c.PyMethod_Function "Link to this definition")
:   *Return value: Borrowed reference.*

    Return the function object associated with the method *meth*.

[PyObject](structures.html#c.PyObject "PyObject") \*PyMethod\_GET\_FUNCTION([PyObject](structures.html#c.PyObject "PyObject") \*meth)[Â¶](#c.PyMethod_GET_FUNCTION "Link to this definition")
:   *Return value: Borrowed reference.*

    Macro version of [`PyMethod_Function()`](#c.PyMethod_Function "PyMethod_Function") which avoids error checking.

[PyObject](structures.html#c.PyObject "PyObject") \*PyMethod\_Self([PyObject](structures.html#c.PyObject "PyObject") \*meth)[Â¶](#c.PyMethod_Self "Link to this definition")
:   *Return value: Borrowed reference.*

    Return the instance associated with the method *meth*.

[PyObject](structures.html#c.PyObject "PyObject") \*PyMethod\_GET\_SELF([PyObject](structures.html#c.PyObject "PyObject") \*meth)[Â¶](#c.PyMethod_GET_SELF "Link to this definition")
:   *Return value: Borrowed reference.*

    Macro version of [`PyMethod_Self()`](#c.PyMethod_Self "PyMethod_Self") which avoids error checking.
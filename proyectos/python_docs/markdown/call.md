# Call Protocol[Â¶](#call-protocol "Link to this heading")

CPython supports two different calling protocols:
*tp\_call* and vectorcall.

## The *tp\_call* Protocol[Â¶](#the-tp-call-protocol "Link to this heading")

Instances of classes that set [`tp_call`](typeobj.html#c.PyTypeObject.tp_call "PyTypeObject.tp_call") are callable.
The signature of the slot is:

```
PyObject *tp_call(PyObject *callable, PyObject *args, PyObject *kwargs);
```

A call is made using a tuple for the positional arguments
and a dict for the keyword arguments, similarly to
`callable(*args, **kwargs)` in Python code.
*args* must be non-NULL (use an empty tuple if there are no arguments)
but *kwargs* may be *NULL* if there are no keyword arguments.

This convention is not only used by *tp\_call*:
[`tp_new`](typeobj.html#c.PyTypeObject.tp_new "PyTypeObject.tp_new") and [`tp_init`](typeobj.html#c.PyTypeObject.tp_init "PyTypeObject.tp_init")
also pass arguments this way.

To call an object, use [`PyObject_Call()`](#c.PyObject_Call "PyObject_Call") or another
[call API](#capi-call).

## The Vectorcall Protocol[Â¶](#the-vectorcall-protocol "Link to this heading")

Added in version 3.9.

The vectorcall protocol was introduced in [**PEP 590**](https://peps.python.org/pep-0590/) as an additional protocol
for making calls more efficient.

As rule of thumb, CPython will prefer the vectorcall for internal calls
if the callable supports it. However, this is not a hard rule.
Additionally, some third-party extensions use *tp\_call* directly
(rather than using [`PyObject_Call()`](#c.PyObject_Call "PyObject_Call")).
Therefore, a class supporting vectorcall must also implement
[`tp_call`](typeobj.html#c.PyTypeObject.tp_call "PyTypeObject.tp_call").
Moreover, the callable must behave the same
regardless of which protocol is used.
The recommended way to achieve this is by setting
`tp_call` to [`PyVectorcall_Call()`](#c.PyVectorcall_Call "PyVectorcall_Call").
This bears repeating:

Warning

A class supporting vectorcall **must** also implement
[`tp_call`](typeobj.html#c.PyTypeObject.tp_call "PyTypeObject.tp_call") with the same semantics.

Changed in version 3.12: The [`Py_TPFLAGS_HAVE_VECTORCALL`](typeobj.html#c.Py_TPFLAGS_HAVE_VECTORCALL "Py_TPFLAGS_HAVE_VECTORCALL") flag is now removed from a class
when the classâs [`__call__()`](../reference/datamodel.html#object.__call__ "object.__call__") method is reassigned.
(This internally sets [`tp_call`](typeobj.html#c.PyTypeObject.tp_call "PyTypeObject.tp_call") only, and thus
may make it behave differently than the vectorcall function.)
In earlier Python versions, vectorcall should only be used with
[`immutable`](typeobj.html#c.Py_TPFLAGS_IMMUTABLETYPE "Py_TPFLAGS_IMMUTABLETYPE") or static types.

A class should not implement vectorcall if that would be slower
than *tp\_call*. For example, if the callee needs to convert
the arguments to an args tuple and kwargs dict anyway, then there is no point
in implementing vectorcall.

Classes can implement the vectorcall protocol by enabling the
[`Py_TPFLAGS_HAVE_VECTORCALL`](typeobj.html#c.Py_TPFLAGS_HAVE_VECTORCALL "Py_TPFLAGS_HAVE_VECTORCALL") flag and setting
[`tp_vectorcall_offset`](typeobj.html#c.PyTypeObject.tp_vectorcall_offset "PyTypeObject.tp_vectorcall_offset") to the offset inside the
object structure where a *vectorcallfunc* appears.
This is a pointer to a function with the following signature:

typedef [PyObject](structures.html#c.PyObject "PyObject") \*(\*vectorcallfunc)([PyObject](structures.html#c.PyObject "PyObject") \*callable, [PyObject](structures.html#c.PyObject "PyObject") \*const \*args, size\_t nargsf, [PyObject](structures.html#c.PyObject "PyObject") \*kwnames)[Â¶](#c.vectorcallfunc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.12.*

* *callable* is the object being called.
* *args* is a C array consisting of the positional arguments followed by the
  :   values of the keyword arguments.
      This can be *NULL* if there are no arguments.
* *nargsf* is the number of positional arguments plus possibly the
  :   [`PY_VECTORCALL_ARGUMENTS_OFFSET`](#c.PY_VECTORCALL_ARGUMENTS_OFFSET "PY_VECTORCALL_ARGUMENTS_OFFSET") flag.
      To get the actual number of positional arguments from *nargsf*,
      use [`PyVectorcall_NARGS()`](#c.PyVectorcall_NARGS "PyVectorcall_NARGS").
* *kwnames* is a tuple containing the names of the keyword arguments;
  :   in other words, the keys of the kwargs dict.
      These names must be strings (instances of `str` or a subclass)
      and they must be unique.
      If there are no keyword arguments, then *kwnames* can instead be *NULL*.

PY\_VECTORCALL\_ARGUMENTS\_OFFSET[Â¶](#c.PY_VECTORCALL_ARGUMENTS_OFFSET "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.12.*

    If this flag is set in a vectorcall *nargsf* argument, the callee is allowed
    to temporarily change `args[-1]`. In other words, *args* points to
    argument 1 (not 0) in the allocated vector.
    The callee must restore the value of `args[-1]` before returning.

    For [`PyObject_VectorcallMethod()`](#c.PyObject_VectorcallMethod "PyObject_VectorcallMethod"), this flag means instead that
    `args[0]` may be changed.

    Whenever they can do so cheaply (without additional allocation), callers
    are encouraged to use [`PY_VECTORCALL_ARGUMENTS_OFFSET`](#c.PY_VECTORCALL_ARGUMENTS_OFFSET "PY_VECTORCALL_ARGUMENTS_OFFSET").
    Doing so will allow callables such as bound methods to make their onward
    calls (which include a prepended *self* argument) very efficiently.

    Added in version 3.8.

To call an object that implements vectorcall, use a [call API](#capi-call)
function as with any other callable.
[`PyObject_Vectorcall()`](#c.PyObject_Vectorcall "PyObject_Vectorcall") will usually be most efficient.

### Recursion Control[Â¶](#recursion-control "Link to this heading")

When using *tp\_call*, callees do not need to worry about
[recursion](exceptions.html#recursion): CPython uses
[`Py_EnterRecursiveCall()`](exceptions.html#c.Py_EnterRecursiveCall "Py_EnterRecursiveCall") and [`Py_LeaveRecursiveCall()`](exceptions.html#c.Py_LeaveRecursiveCall "Py_LeaveRecursiveCall")
for calls made using *tp\_call*.

For efficiency, this is not the case for calls done using vectorcall:
the callee should use *Py\_EnterRecursiveCall* and *Py\_LeaveRecursiveCall*
if needed.

### Vectorcall Support API[Â¶](#vectorcall-support-api "Link to this heading")

[Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") PyVectorcall\_NARGS(size\_t nargsf)[Â¶](#c.PyVectorcall_NARGS "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.12.*

    Given a vectorcall *nargsf* argument, return the actual number of
    arguments.
    Currently equivalent to:

    ```
    (Py_ssize_t)(nargsf & ~PY_VECTORCALL_ARGUMENTS_OFFSET)
    ```

    However, the function `PyVectorcall_NARGS` should be used to allow
    for future extensions.

    Added in version 3.8.

[vectorcallfunc](#c.vectorcallfunc "vectorcallfunc") PyVectorcall\_Function([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyVectorcall_Function "Link to this definition")
:   If *op* does not support the vectorcall protocol (either because the type
    does not or because the specific instance does not), return *NULL*.
    Otherwise, return the vectorcall function pointer stored in *op*.
    This function never raises an exception.

    This is mostly useful to check whether or not *op* supports vectorcall,
    which can be done by checking `PyVectorcall_Function(op) != NULL`.

    Added in version 3.9.

[PyObject](structures.html#c.PyObject "PyObject") \*PyVectorcall\_Call([PyObject](structures.html#c.PyObject "PyObject") \*callable, [PyObject](structures.html#c.PyObject "PyObject") \*tuple, [PyObject](structures.html#c.PyObject "PyObject") \*dict)[Â¶](#c.PyVectorcall_Call "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.12.*

    Call *callable*âs [`vectorcallfunc`](#c.vectorcallfunc "vectorcallfunc") with positional and keyword
    arguments given in a tuple and dict, respectively.

    This is a specialized function, intended to be put in the
    [`tp_call`](typeobj.html#c.PyTypeObject.tp_call "PyTypeObject.tp_call") slot or be used in an implementation of `tp_call`.
    It does not check the [`Py_TPFLAGS_HAVE_VECTORCALL`](typeobj.html#c.Py_TPFLAGS_HAVE_VECTORCALL "Py_TPFLAGS_HAVE_VECTORCALL") flag
    and it does not fall back to `tp_call`.

    Added in version 3.8.

## Object Calling API[Â¶](#object-calling-api "Link to this heading")

Various functions are available for calling a Python object.
Each converts its arguments to a convention supported by the called object â
either *tp\_call* or vectorcall.
In order to do as little conversion as possible, pick one that best fits
the format of data you have available.

The following table summarizes the available functions;
please see individual documentation for details.

| Function | callable | args | kwargs |
| --- | --- | --- | --- |
| [`PyObject_Call()`](#c.PyObject_Call "PyObject_Call") | `PyObject *` | tuple | dict/`NULL` |
| [`PyObject_CallNoArgs()`](#c.PyObject_CallNoArgs "PyObject_CallNoArgs") | `PyObject *` | â | â |
| [`PyObject_CallOneArg()`](#c.PyObject_CallOneArg "PyObject_CallOneArg") | `PyObject *` | 1 object | â |
| [`PyObject_CallObject()`](#c.PyObject_CallObject "PyObject_CallObject") | `PyObject *` | tuple/`NULL` | â |
| [`PyObject_CallFunction()`](#c.PyObject_CallFunction "PyObject_CallFunction") | `PyObject *` | format | â |
| [`PyObject_CallMethod()`](#c.PyObject_CallMethod "PyObject_CallMethod") | obj + `char*` | format | â |
| [`PyObject_CallFunctionObjArgs()`](#c.PyObject_CallFunctionObjArgs "PyObject_CallFunctionObjArgs") | `PyObject *` | variadic | â |
| [`PyObject_CallMethodObjArgs()`](#c.PyObject_CallMethodObjArgs "PyObject_CallMethodObjArgs") | obj + name | variadic | â |
| [`PyObject_CallMethodNoArgs()`](#c.PyObject_CallMethodNoArgs "PyObject_CallMethodNoArgs") | obj + name | â | â |
| [`PyObject_CallMethodOneArg()`](#c.PyObject_CallMethodOneArg "PyObject_CallMethodOneArg") | obj + name | 1 object | â |
| [`PyObject_Vectorcall()`](#c.PyObject_Vectorcall "PyObject_Vectorcall") | `PyObject *` | vectorcall | vectorcall |
| [`PyObject_VectorcallDict()`](#c.PyObject_VectorcallDict "PyObject_VectorcallDict") | `PyObject *` | vectorcall | dict/`NULL` |
| [`PyObject_VectorcallMethod()`](#c.PyObject_VectorcallMethod "PyObject_VectorcallMethod") | arg + name | vectorcall | vectorcall |

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_Call([PyObject](structures.html#c.PyObject "PyObject") \*callable, [PyObject](structures.html#c.PyObject "PyObject") \*args, [PyObject](structures.html#c.PyObject "PyObject") \*kwargs)[Â¶](#c.PyObject_Call "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Call a callable Python object *callable*, with arguments given by the
    tuple *args*, and named arguments given by the dictionary *kwargs*.

    *args* must not be *NULL*; use an empty tuple if no arguments are needed.
    If no named arguments are needed, *kwargs* can be *NULL*.

    Return the result of the call on success, or raise an exception and return
    *NULL* on failure.

    This is the equivalent of the Python expression:
    `callable(*args, **kwargs)`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_CallNoArgs([PyObject](structures.html#c.PyObject "PyObject") \*callable)[Â¶](#c.PyObject_CallNoArgs "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Call a callable Python object *callable* without any arguments. It is the
    most efficient way to call a callable Python object without any argument.

    Return the result of the call on success, or raise an exception and return
    *NULL* on failure.

    Added in version 3.9.

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_CallOneArg([PyObject](structures.html#c.PyObject "PyObject") \*callable, [PyObject](structures.html#c.PyObject "PyObject") \*arg)[Â¶](#c.PyObject_CallOneArg "Link to this definition")
:   *Return value: New reference.*

    Call a callable Python object *callable* with exactly 1 positional argument
    *arg* and no keyword arguments.

    Return the result of the call on success, or raise an exception and return
    *NULL* on failure.

    Added in version 3.9.

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_CallObject([PyObject](structures.html#c.PyObject "PyObject") \*callable, [PyObject](structures.html#c.PyObject "PyObject") \*args)[Â¶](#c.PyObject_CallObject "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Call a callable Python object *callable*, with arguments given by the
    tuple *args*. If no arguments are needed, then *args* can be *NULL*.

    Return the result of the call on success, or raise an exception and return
    *NULL* on failure.

    This is the equivalent of the Python expression: `callable(*args)`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_CallFunction([PyObject](structures.html#c.PyObject "PyObject") \*callable, const char \*format, ...)[Â¶](#c.PyObject_CallFunction "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Call a callable Python object *callable*, with a variable number of C arguments.
    The C arguments are described using a [`Py_BuildValue()`](arg.html#c.Py_BuildValue "Py_BuildValue") style format
    string. The format can be *NULL*, indicating that no arguments are provided.

    Return the result of the call on success, or raise an exception and return
    *NULL* on failure.

    This is the equivalent of the Python expression: `callable(*args)`.

    Note that if you only pass [PyObject](structures.html#c.PyObject "PyObject")\* args,
    [`PyObject_CallFunctionObjArgs()`](#c.PyObject_CallFunctionObjArgs "PyObject_CallFunctionObjArgs") is a faster alternative.

    Changed in version 3.4: The type of *format* was changed from `char *`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_CallMethod([PyObject](structures.html#c.PyObject "PyObject") \*obj, const char \*name, const char \*format, ...)[Â¶](#c.PyObject_CallMethod "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Call the method named *name* of object *obj* with a variable number of C
    arguments. The C arguments are described by a [`Py_BuildValue()`](arg.html#c.Py_BuildValue "Py_BuildValue") format
    string that should produce a tuple.

    The format can be *NULL*, indicating that no arguments are provided.

    Return the result of the call on success, or raise an exception and return
    *NULL* on failure.

    This is the equivalent of the Python expression:
    `obj.name(arg1, arg2, ...)`.

    Note that if you only pass [PyObject](structures.html#c.PyObject "PyObject")\* args,
    [`PyObject_CallMethodObjArgs()`](#c.PyObject_CallMethodObjArgs "PyObject_CallMethodObjArgs") is a faster alternative.

    Changed in version 3.4: The types of *name* and *format* were changed from `char *`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_CallFunctionObjArgs([PyObject](structures.html#c.PyObject "PyObject") \*callable, ...)[Â¶](#c.PyObject_CallFunctionObjArgs "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Call a callable Python object *callable*, with a variable number of
    [PyObject](structures.html#c.PyObject "PyObject")\* arguments. The arguments are provided as a variable number
    of parameters followed by *NULL*.

    Return the result of the call on success, or raise an exception and return
    *NULL* on failure.

    This is the equivalent of the Python expression:
    `callable(arg1, arg2, ...)`.

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_CallMethodObjArgs([PyObject](structures.html#c.PyObject "PyObject") \*obj, [PyObject](structures.html#c.PyObject "PyObject") \*name, ...)[Â¶](#c.PyObject_CallMethodObjArgs "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable).*

    Call a method of the Python object *obj*, where the name of the method is given as a
    Python string object in *name*. It is called with a variable number of
    [PyObject](structures.html#c.PyObject "PyObject")\* arguments. The arguments are provided as a variable number
    of parameters followed by *NULL*.

    Return the result of the call on success, or raise an exception and return
    *NULL* on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_CallMethodNoArgs([PyObject](structures.html#c.PyObject "PyObject") \*obj, [PyObject](structures.html#c.PyObject "PyObject") \*name)[Â¶](#c.PyObject_CallMethodNoArgs "Link to this definition")
:   Call a method of the Python object *obj* without arguments,
    where the name of the method is given as a Python string object in *name*.

    Return the result of the call on success, or raise an exception and return
    *NULL* on failure.

    Added in version 3.9.

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_CallMethodOneArg([PyObject](structures.html#c.PyObject "PyObject") \*obj, [PyObject](structures.html#c.PyObject "PyObject") \*name, [PyObject](structures.html#c.PyObject "PyObject") \*arg)[Â¶](#c.PyObject_CallMethodOneArg "Link to this definition")
:   Call a method of the Python object *obj* with a single positional argument
    *arg*, where the name of the method is given as a Python string object in
    *name*.

    Return the result of the call on success, or raise an exception and return
    *NULL* on failure.

    Added in version 3.9.

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_Vectorcall([PyObject](structures.html#c.PyObject "PyObject") \*callable, [PyObject](structures.html#c.PyObject "PyObject") \*const \*args, size\_t nargsf, [PyObject](structures.html#c.PyObject "PyObject") \*kwnames)[Â¶](#c.PyObject_Vectorcall "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.12.*

    Call a callable Python object *callable*.
    The arguments are the same as for [`vectorcallfunc`](#c.vectorcallfunc "vectorcallfunc").
    If *callable* supports [vectorcall](#vectorcall), this directly calls
    the vectorcall function stored in *callable*.

    Return the result of the call on success, or raise an exception and return
    *NULL* on failure.

    Added in version 3.8: as `_PyObject_Vectorcall`

    Changed in version 3.9: Renamed to the current name, without the leading underscore.
    The old provisional name is [soft deprecated](../glossary.html#term-soft-deprecated).

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_VectorcallDict([PyObject](structures.html#c.PyObject "PyObject") \*callable, [PyObject](structures.html#c.PyObject "PyObject") \*const \*args, size\_t nargsf, [PyObject](structures.html#c.PyObject "PyObject") \*kwdict)[Â¶](#c.PyObject_VectorcallDict "Link to this definition")
:   Call *callable* with positional arguments passed exactly as in the [vectorcall](#vectorcall) protocol,
    but with keyword arguments passed as a dictionary *kwdict*.
    The *args* array contains only the positional arguments.

    Regardless of which protocol is used internally,
    a conversion of arguments needs to be done.
    Therefore, this function should only be used if the caller
    already has a dictionary ready to use for the keyword arguments,
    but not a tuple for the positional arguments.

    Added in version 3.9.

[PyObject](structures.html#c.PyObject "PyObject") \*PyObject\_VectorcallMethod([PyObject](structures.html#c.PyObject "PyObject") \*name, [PyObject](structures.html#c.PyObject "PyObject") \*const \*args, size\_t nargsf, [PyObject](structures.html#c.PyObject "PyObject") \*kwnames)[Â¶](#c.PyObject_VectorcallMethod "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.12.*

    Call a method using the vectorcall calling convention. The name of the method
    is given as a Python string *name*. The object whose method is called is
    *args[0]*, and the *args* array starting at *args[1]* represents the arguments
    of the call. There must be at least one positional argument.
    *nargsf* is the number of positional arguments including *args[0]*,
    plus [`PY_VECTORCALL_ARGUMENTS_OFFSET`](#c.PY_VECTORCALL_ARGUMENTS_OFFSET "PY_VECTORCALL_ARGUMENTS_OFFSET") if the value of `args[0]` may
    temporarily be changed. Keyword arguments can be passed just like in
    [`PyObject_Vectorcall()`](#c.PyObject_Vectorcall "PyObject_Vectorcall").

    If the object has the [`Py_TPFLAGS_METHOD_DESCRIPTOR`](typeobj.html#c.Py_TPFLAGS_METHOD_DESCRIPTOR "Py_TPFLAGS_METHOD_DESCRIPTOR") feature,
    this will call the unbound method object with the full
    *args* vector as arguments.

    Return the result of the call on success, or raise an exception and return
    *NULL* on failure.

    Added in version 3.9.

## Call Support API[Â¶](#call-support-api "Link to this heading")

int PyCallable\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyCallable_Check "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Determine if the object *o* is callable. Return `1` if the object is callable
    and `0` otherwise. This function always succeeds.
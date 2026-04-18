# Function Objects[Â¶](#function-objects "Link to this heading")

There are a few functions specific to Python functions.

type PyFunctionObject[Â¶](#c.PyFunctionObject "Link to this definition")
:   The C structure used for functions.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyFunction\_Type[Â¶](#c.PyFunction_Type "Link to this definition")
:   This is an instance of [`PyTypeObject`](type.html#c.PyTypeObject "PyTypeObject") and represents the Python function
    type. It is exposed to Python programmers as `types.FunctionType`.

int PyFunction\_Check([PyObject](structures.html#c.PyObject "PyObject") \*o)[Â¶](#c.PyFunction_Check "Link to this definition")
:   Return true if *o* is a function object (has type [`PyFunction_Type`](#c.PyFunction_Type "PyFunction_Type")).
    The parameter must not be `NULL`. This function always succeeds.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_New([PyObject](structures.html#c.PyObject "PyObject") \*code, [PyObject](structures.html#c.PyObject "PyObject") \*globals)[Â¶](#c.PyFunction_New "Link to this definition")
:   *Return value: New reference.*

    Return a new function object associated with the code object *code*. *globals*
    must be a dictionary with the global variables accessible to the function.

    The functionâs docstring and name are retrieved from the code object.
    [`__module__`](../reference/datamodel.html#function.__module__ "function.__module__")
    is retrieved from *globals*. The argument defaults, annotations and closure are
    set to `NULL`. [`__qualname__`](../reference/datamodel.html#function.__qualname__ "function.__qualname__") is set to the same value as
    the code objectâs [`co_qualname`](../reference/datamodel.html#codeobject.co_qualname "codeobject.co_qualname") field.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_NewWithQualName([PyObject](structures.html#c.PyObject "PyObject") \*code, [PyObject](structures.html#c.PyObject "PyObject") \*globals, [PyObject](structures.html#c.PyObject "PyObject") \*qualname)[Â¶](#c.PyFunction_NewWithQualName "Link to this definition")
:   *Return value: New reference.*

    As [`PyFunction_New()`](#c.PyFunction_New "PyFunction_New"), but also allows setting the function objectâs
    [`__qualname__`](../reference/datamodel.html#function.__qualname__ "function.__qualname__") attribute.
    *qualname* should be a unicode object or `NULL`;
    if `NULL`, the `__qualname__` attribute is set to the same value as
    the code objectâs [`co_qualname`](../reference/datamodel.html#codeobject.co_qualname "codeobject.co_qualname") field.

    Added in version 3.3.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GetCode([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GetCode "Link to this definition")
:   *Return value: Borrowed reference.*

    Return the code object associated with the function object *op*.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GetGlobals([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GetGlobals "Link to this definition")
:   *Return value: Borrowed reference.*

    Return the globals dictionary associated with the function object *op*.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GetModule([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GetModule "Link to this definition")
:   *Return value: Borrowed reference.*

    Return a [borrowed reference](../glossary.html#term-borrowed-reference) to the [`__module__`](../reference/datamodel.html#function.__module__ "function.__module__")
    attribute of the [function object](../reference/datamodel.html#user-defined-funcs) *op*.
    It can be *NULL*.

    This is normally a [`string`](../library/stdtypes.html#str "str") containing the module name,
    but can be set to any other object by Python code.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GetDefaults([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GetDefaults "Link to this definition")
:   *Return value: Borrowed reference.*

    Return the argument default values of the function object *op*. This can be a
    tuple of arguments or `NULL`.

int PyFunction\_SetDefaults([PyObject](structures.html#c.PyObject "PyObject") \*op, [PyObject](structures.html#c.PyObject "PyObject") \*defaults)[Â¶](#c.PyFunction_SetDefaults "Link to this definition")
:   Set the argument default values for the function object *op*. *defaults* must be
    `Py_None` or a tuple.

    Raises [`SystemError`](../library/exceptions.html#SystemError "SystemError") and returns `-1` on failure.

void PyFunction\_SetVectorcall([PyFunctionObject](#c.PyFunctionObject "PyFunctionObject") \*func, [vectorcallfunc](call.html#c.vectorcallfunc "vectorcallfunc") vectorcall)[Â¶](#c.PyFunction_SetVectorcall "Link to this definition")
:   Set the vectorcall field of a given function object *func*.

    Warning: extensions using this API must preserve the behavior
    of the unaltered (default) vectorcall function!

    Added in version 3.12.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GetKwDefaults([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GetKwDefaults "Link to this definition")
:   *Return value: Borrowed reference.*

    Return the keyword-only argument default values of the function object *op*. This can be a
    dictionary of arguments or `NULL`.

int PyFunction\_SetKwDefaults([PyObject](structures.html#c.PyObject "PyObject") \*op, [PyObject](structures.html#c.PyObject "PyObject") \*defaults)[Â¶](#c.PyFunction_SetKwDefaults "Link to this definition")
:   Set the keyword-only argument default values of the function object *op*.
    *defaults* must be a dictionary of keyword-only arguments or `Py_None`.

    This function returns `0` on success, and returns `-1` with an exception
    set on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GetClosure([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GetClosure "Link to this definition")
:   *Return value: Borrowed reference.*

    Return the closure associated with the function object *op*. This can be `NULL`
    or a tuple of cell objects.

int PyFunction\_SetClosure([PyObject](structures.html#c.PyObject "PyObject") \*op, [PyObject](structures.html#c.PyObject "PyObject") \*closure)[Â¶](#c.PyFunction_SetClosure "Link to this definition")
:   Set the closure associated with the function object *op*. *closure* must be
    `Py_None` or a tuple of cell objects.

    Raises [`SystemError`](../library/exceptions.html#SystemError "SystemError") and returns `-1` on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GetAnnotations([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GetAnnotations "Link to this definition")
:   *Return value: Borrowed reference.*

    Return the annotations of the function object *op*. This can be a
    mutable dictionary or `NULL`.

int PyFunction\_SetAnnotations([PyObject](structures.html#c.PyObject "PyObject") \*op, [PyObject](structures.html#c.PyObject "PyObject") \*annotations)[Â¶](#c.PyFunction_SetAnnotations "Link to this definition")
:   Set the annotations for the function object *op*. *annotations*
    must be a dictionary or `Py_None`.

    Raises [`SystemError`](../library/exceptions.html#SystemError "SystemError") and returns `-1` on failure.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GET\_CODE([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GET_CODE "Link to this definition")

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GET\_GLOBALS([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GET_GLOBALS "Link to this definition")

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GET\_MODULE([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GET_MODULE "Link to this definition")

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GET\_DEFAULTS([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GET_DEFAULTS "Link to this definition")

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GET\_KW\_DEFAULTS([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GET_KW_DEFAULTS "Link to this definition")

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GET\_CLOSURE([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GET_CLOSURE "Link to this definition")

[PyObject](structures.html#c.PyObject "PyObject") \*PyFunction\_GET\_ANNOTATIONS([PyObject](structures.html#c.PyObject "PyObject") \*op)[Â¶](#c.PyFunction_GET_ANNOTATIONS "Link to this definition")
:   *Return value: Borrowed reference.*

    These functions are similar to their `PyFunction_Get*` counterparts, but
    do not do type checking. Passing anything other than an instance of
    [`PyFunction_Type`](#c.PyFunction_Type "PyFunction_Type") is undefined behavior.

int PyFunction\_AddWatcher([PyFunction\_WatchCallback](#c.PyFunction_WatchCallback "PyFunction_WatchCallback") callback)[Â¶](#c.PyFunction_AddWatcher "Link to this definition")
:   Register *callback* as a function watcher for the current interpreter.
    Return an ID which may be passed to [`PyFunction_ClearWatcher()`](#c.PyFunction_ClearWatcher "PyFunction_ClearWatcher").
    In case of error (e.g. no more watcher IDs available),
    return `-1` and set an exception.

    Added in version 3.12.

int PyFunction\_ClearWatcher(int watcher\_id)[Â¶](#c.PyFunction_ClearWatcher "Link to this definition")
:   Clear watcher identified by *watcher\_id* previously returned from
    [`PyFunction_AddWatcher()`](#c.PyFunction_AddWatcher "PyFunction_AddWatcher") for the current interpreter.
    Return `0` on success, or `-1` and set an exception on error
    (e.g. if the given *watcher\_id* was never registered.)

    Added in version 3.12.

type PyFunction\_WatchEvent[Â¶](#c.PyFunction_WatchEvent "Link to this definition")
:   > Enumeration of possible function watcher events:
    >
    > * `PyFunction_EVENT_CREATE`
    > * `PyFunction_EVENT_DESTROY`
    > * `PyFunction_EVENT_MODIFY_CODE`
    > * `PyFunction_EVENT_MODIFY_DEFAULTS`
    > * `PyFunction_EVENT_MODIFY_KWDEFAULTS`

    Added in version 3.12.

typedef int (\*PyFunction\_WatchCallback)([PyFunction\_WatchEvent](#c.PyFunction_WatchEvent "PyFunction_WatchEvent") event, [PyFunctionObject](#c.PyFunctionObject "PyFunctionObject") \*func, [PyObject](structures.html#c.PyObject "PyObject") \*new\_value)[Â¶](#c.PyFunction_WatchCallback "Link to this definition")
:   Type of a function watcher callback function.

    If *event* is `PyFunction_EVENT_CREATE` or `PyFunction_EVENT_DESTROY`
    then *new\_value* will be `NULL`. Otherwise, *new\_value* will hold a
    [borrowed reference](../glossary.html#term-borrowed-reference) to the new value that is about to be stored in
    *func* for the attribute that is being modified.

    The callback may inspect but must not modify *func*; doing so could have
    unpredictable effects, including infinite recursion.

    If *event* is `PyFunction_EVENT_CREATE`, then the callback is invoked
    after *func* has been fully initialized. Otherwise, the callback is invoked
    before the modification to *func* takes place, so the prior state of *func*
    can be inspected. The runtime is permitted to optimize away the creation of
    function objects when possible. In such cases no event will be emitted.
    Although this creates the possibility of an observable difference of
    runtime behavior depending on optimization decisions, it does not change
    the semantics of the Python code being executed.

    If *event* is `PyFunction_EVENT_DESTROY`, Taking a reference in the
    callback to the about-to-be-destroyed function will resurrect it, preventing
    it from being freed at this time. When the resurrected object is destroyed
    later, any watcher callbacks active at that time will be called again.

    If the callback sets an exception, it must return `-1`; this exception will
    be printed as an unraisable exception using [`PyErr_WriteUnraisable()`](exceptions.html#c.PyErr_WriteUnraisable "PyErr_WriteUnraisable").
    Otherwise it should return `0`.

    There may already be a pending exception set on entry to the callback. In
    this case, the callback should return `0` with the same exception still
    set. This means the callback may not call any other API that can set an
    exception unless it saves and clears the exception state first, and restores
    it before returning.

    Added in version 3.12.
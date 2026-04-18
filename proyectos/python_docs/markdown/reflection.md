# Reflection[Â¶](#reflection "Link to this heading")

[PyObject](structures.html#c.PyObject "PyObject") \*PyEval\_GetBuiltins(void)[Â¶](#c.PyEval_GetBuiltins "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable).*

    Deprecated since version 3.13: Use [`PyEval_GetFrameBuiltins()`](#c.PyEval_GetFrameBuiltins "PyEval_GetFrameBuiltins") instead.

    Return a dictionary of the builtins in the current execution frame,
    or the interpreter of the thread state if no frame is currently executing.

[PyObject](structures.html#c.PyObject "PyObject") \*PyEval\_GetLocals(void)[Â¶](#c.PyEval_GetLocals "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable).*

    Deprecated since version 3.13: Use either [`PyEval_GetFrameLocals()`](#c.PyEval_GetFrameLocals "PyEval_GetFrameLocals") to obtain the same behaviour as calling
    [`locals()`](../library/functions.html#locals "locals") in Python code, or else call [`PyFrame_GetLocals()`](frame.html#c.PyFrame_GetLocals "PyFrame_GetLocals") on the result
    of [`PyEval_GetFrame()`](#c.PyEval_GetFrame "PyEval_GetFrame") to access the [`f_locals`](../reference/datamodel.html#frame.f_locals "frame.f_locals") attribute of the
    currently executing frame.

    Return a mapping providing access to the local variables in the current execution frame,
    or `NULL` if no frame is currently executing.

    Refer to [`locals()`](../library/functions.html#locals "locals") for details of the mapping returned at different scopes.

    As this function returns a [borrowed reference](../glossary.html#term-borrowed-reference), the dictionary returned for
    [optimized scopes](../glossary.html#term-optimized-scope) is cached on the frame object and will remain
    alive as long as the frame object does. Unlike [`PyEval_GetFrameLocals()`](#c.PyEval_GetFrameLocals "PyEval_GetFrameLocals") and
    [`locals()`](../library/functions.html#locals "locals"), subsequent calls to this function in the same frame will update the
    contents of the cached dictionary to reflect changes in the state of the local variables
    rather than returning a new snapshot.

    Changed in version 3.13: As part of [**PEP 667**](https://peps.python.org/pep-0667/), [`PyFrame_GetLocals()`](frame.html#c.PyFrame_GetLocals "PyFrame_GetLocals"), [`locals()`](../library/functions.html#locals "locals"), and
    [`FrameType.f_locals`](../reference/datamodel.html#frame.f_locals "frame.f_locals") no longer make use of the shared cache
    dictionary. Refer to the [Whatâs New entry](../whatsnew/3.13.html#whatsnew313-locals-semantics) for
    additional details.

[PyObject](structures.html#c.PyObject "PyObject") \*PyEval\_GetGlobals(void)[Â¶](#c.PyEval_GetGlobals "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable).*

    Deprecated since version 3.13: Use [`PyEval_GetFrameGlobals()`](#c.PyEval_GetFrameGlobals "PyEval_GetFrameGlobals") instead.

    Return a dictionary of the global variables in the current execution frame,
    or `NULL` if no frame is currently executing.

[PyFrameObject](frame.html#c.PyFrameObject "PyFrameObject") \*PyEval\_GetFrame(void)[Â¶](#c.PyEval_GetFrame "Link to this definition")
:   *Return value: Borrowed reference.* *Part of the [Stable ABI](stable.html#stable).*

    Return the [attached thread state](../glossary.html#term-attached-thread-state)âs frame, which is `NULL` if no frame is
    currently executing.

    See also [`PyThreadState_GetFrame()`](threads.html#c.PyThreadState_GetFrame "PyThreadState_GetFrame").

[PyObject](structures.html#c.PyObject "PyObject") \*PyEval\_GetFrameBuiltins(void)[Â¶](#c.PyEval_GetFrameBuiltins "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.13.*

    Return a dictionary of the builtins in the current execution frame,
    or the interpreter of the thread state if no frame is currently executing.

    Added in version 3.13.

[PyObject](structures.html#c.PyObject "PyObject") \*PyEval\_GetFrameLocals(void)[Â¶](#c.PyEval_GetFrameLocals "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.13.*

    Return a dictionary of the local variables in the current execution frame,
    or `NULL` if no frame is currently executing. Equivalent to calling
    [`locals()`](../library/functions.html#locals "locals") in Python code.

    To access [`f_locals`](../reference/datamodel.html#frame.f_locals "frame.f_locals") on the current frame without making an independent
    snapshot in [optimized scopes](../glossary.html#term-optimized-scope), call [`PyFrame_GetLocals()`](frame.html#c.PyFrame_GetLocals "PyFrame_GetLocals")
    on the result of [`PyEval_GetFrame()`](#c.PyEval_GetFrame "PyEval_GetFrame").

    Added in version 3.13.

[PyObject](structures.html#c.PyObject "PyObject") \*PyEval\_GetFrameGlobals(void)[Â¶](#c.PyEval_GetFrameGlobals "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.13.*

    Return a dictionary of the global variables in the current execution frame,
    or `NULL` if no frame is currently executing. Equivalent to calling
    [`globals()`](../library/functions.html#globals "globals") in Python code.

    Added in version 3.13.

const char \*PyEval\_GetFuncName([PyObject](structures.html#c.PyObject "PyObject") \*func)[Â¶](#c.PyEval_GetFuncName "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return the name of *func* if it is a function, class or instance object, else the
    name of *func*s type.

const char \*PyEval\_GetFuncDesc([PyObject](structures.html#c.PyObject "PyObject") \*func)[Â¶](#c.PyEval_GetFuncDesc "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable).*

    Return a description string, depending on the type of *func*.
    Return values include â()â for functions and methods, â constructorâ,
    â instanceâ, and â objectâ. Concatenated with the result of
    [`PyEval_GetFuncName()`](#c.PyEval_GetFuncName "PyEval_GetFuncName"), the result will be a description of
    *func*.
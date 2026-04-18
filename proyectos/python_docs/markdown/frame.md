# Frame Objects[Â¶](#frame-objects "Link to this heading")

type PyFrameObject[Â¶](#c.PyFrameObject "Link to this definition")
:   *Part of the [Limited API](stable.html#stable) (as an opaque struct).*

    The C structure of the objects used to describe frame objects.

    There are no public members in this structure.

    Changed in version 3.11: The members of this structure were removed from the public C API.
    Refer to the [Whatâs New entry](../whatsnew/3.11.html#pyframeobject-3-11-hiding)
    for details.

The [`PyEval_GetFrame()`](reflection.html#c.PyEval_GetFrame "PyEval_GetFrame") and [`PyThreadState_GetFrame()`](threads.html#c.PyThreadState_GetFrame "PyThreadState_GetFrame") functions
can be used to get a frame object.

See also [Reflection](reflection.html#reflection).

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyFrame\_Type[Â¶](#c.PyFrame_Type "Link to this definition")
:   The type of frame objects.
    It is the same object as [`types.FrameType`](../library/types.html#types.FrameType "types.FrameType") in the Python layer.

    Changed in version 3.11: Previously, this type was only available after including
    `<frameobject.h>`.

[PyFrameObject](#c.PyFrameObject "PyFrameObject") \*PyFrame\_New([PyThreadState](threads.html#c.PyThreadState "PyThreadState") \*tstate, [PyCodeObject](code.html#c.PyCodeObject "PyCodeObject") \*code, [PyObject](structures.html#c.PyObject "PyObject") \*globals, [PyObject](structures.html#c.PyObject "PyObject") \*locals)[Â¶](#c.PyFrame_New "Link to this definition")
:   Create a new frame object. This function returns a [strong reference](../glossary.html#term-strong-reference)
    to the new frame object on success, and returns `NULL` with an exception
    set on failure.

int PyFrame\_Check([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyFrame_Check "Link to this definition")
:   Return non-zero if *obj* is a frame object.

    Changed in version 3.11: Previously, this function was only available after including
    `<frameobject.h>`.

[PyFrameObject](#c.PyFrameObject "PyFrameObject") \*PyFrame\_GetBack([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*frame)[Â¶](#c.PyFrame_GetBack "Link to this definition")
:   *Return value: New reference.*

    Get the *frame* next outer frame.

    Return a [strong reference](../glossary.html#term-strong-reference), or `NULL` if *frame* has no outer
    frame.
    This raises no exceptions.

    Added in version 3.9.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFrame\_GetBuiltins([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*frame)[Â¶](#c.PyFrame_GetBuiltins "Link to this definition")
:   *Return value: New reference.*

    Get the *frame*âs [`f_builtins`](../reference/datamodel.html#frame.f_builtins "frame.f_builtins") attribute.

    Return a [strong reference](../glossary.html#term-strong-reference). The result cannot be `NULL`.

    Added in version 3.11.

[PyCodeObject](code.html#c.PyCodeObject "PyCodeObject") \*PyFrame\_GetCode([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*frame)[Â¶](#c.PyFrame_GetCode "Link to this definition")
:   *Return value: New reference.* *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Get the *frame* code.

    Return a [strong reference](../glossary.html#term-strong-reference).

    The result (frame code) cannot be `NULL`.

    Added in version 3.9.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFrame\_GetGenerator([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*frame)[Â¶](#c.PyFrame_GetGenerator "Link to this definition")
:   *Return value: New reference.*

    Get the generator, coroutine, or async generator that owns this frame,
    or `NULL` if this frame is not owned by a generator.
    Does not raise an exception, even if the return value is `NULL`.

    Return a [strong reference](../glossary.html#term-strong-reference), or `NULL`.

    Added in version 3.11.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFrame\_GetGlobals([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*frame)[Â¶](#c.PyFrame_GetGlobals "Link to this definition")
:   *Return value: New reference.*

    Get the *frame*âs [`f_globals`](../reference/datamodel.html#frame.f_globals "frame.f_globals") attribute.

    Return a [strong reference](../glossary.html#term-strong-reference). The result cannot be `NULL`.

    Added in version 3.11.

int PyFrame\_GetLasti([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*frame)[Â¶](#c.PyFrame_GetLasti "Link to this definition")
:   Get the *frame*âs [`f_lasti`](../reference/datamodel.html#frame.f_lasti "frame.f_lasti") attribute.

    Returns -1 if `frame.f_lasti` is `None`.

    Added in version 3.11.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFrame\_GetVar([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*frame, [PyObject](structures.html#c.PyObject "PyObject") \*name)[Â¶](#c.PyFrame_GetVar "Link to this definition")
:   *Return value: New reference.*

    Get the variable *name* of *frame*.

    * Return a [strong reference](../glossary.html#term-strong-reference) to the variable value on success.
    * Raise [`NameError`](../library/exceptions.html#NameError "NameError") and return `NULL` if the variable does not exist.
    * Raise an exception and return `NULL` on error.

    *name* type must be a [`str`](../library/stdtypes.html#str "str").

    Added in version 3.12.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFrame\_GetVarString([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*frame, const char \*name)[Â¶](#c.PyFrame_GetVarString "Link to this definition")
:   *Return value: New reference.*

    Similar to [`PyFrame_GetVar()`](#c.PyFrame_GetVar "PyFrame_GetVar"), but the variable name is a C string
    encoded in UTF-8.

    Added in version 3.12.

[PyObject](structures.html#c.PyObject "PyObject") \*PyFrame\_GetLocals([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*frame)[Â¶](#c.PyFrame_GetLocals "Link to this definition")
:   *Return value: New reference.*

    Get the *frame*âs [`f_locals`](../reference/datamodel.html#frame.f_locals "frame.f_locals") attribute.
    If the frame refers to an [optimized scope](../glossary.html#term-optimized-scope), this returns a
    write-through proxy object that allows modifying the locals.
    In all other cases (classes, modules, [`exec()`](../library/functions.html#exec "exec"), [`eval()`](../library/functions.html#eval "eval")) it returns
    the mapping representing the frame locals directly (as described for
    [`locals()`](../library/functions.html#locals "locals")).

    Return a [strong reference](../glossary.html#term-strong-reference).

    Added in version 3.11.

    Changed in version 3.13: As part of [**PEP 667**](https://peps.python.org/pep-0667/), return an instance of [`PyFrameLocalsProxy_Type`](#c.PyFrameLocalsProxy_Type "PyFrameLocalsProxy_Type").

int PyFrame\_GetLineNumber([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*frame)[Â¶](#c.PyFrame_GetLineNumber "Link to this definition")
:   *Part of the [Stable ABI](stable.html#stable) since version 3.10.*

    Return the line number that *frame* is currently executing.

## Frame Locals Proxies[Â¶](#frame-locals-proxies "Link to this heading")

Added in version 3.13.

The [`f_locals`](../reference/datamodel.html#frame.f_locals "frame.f_locals") attribute on a [frame object](../reference/datamodel.html#frame-objects)
is an instance of a âframe-locals proxyâ. The proxy object exposes a
write-through view of the underlying locals dictionary for the frame. This
ensures that the variables exposed by `f_locals` are always up to date with
the live local variables in the frame itself.

See [**PEP 667**](https://peps.python.org/pep-0667/) for more information.

[PyTypeObject](type.html#c.PyTypeObject "PyTypeObject") PyFrameLocalsProxy\_Type[Â¶](#c.PyFrameLocalsProxy_Type "Link to this definition")
:   The type of frame [`locals()`](../library/functions.html#locals "locals") proxy objects.

int PyFrameLocalsProxy\_Check([PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyFrameLocalsProxy_Check "Link to this definition")
:   Return non-zero if *obj* is a frame [`locals()`](../library/functions.html#locals "locals") proxy.

## Legacy Local Variable APIs[Â¶](#legacy-local-variable-apis "Link to this heading")

These APIs are [soft deprecated](../glossary.html#term-soft-deprecated). As of Python 3.13, they do nothing.
They exist solely for backwards compatibility.

void PyFrame\_LocalsToFast([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*f, int clear)[Â¶](#c.PyFrame_LocalsToFast "Link to this definition")
:   This function is [soft deprecated](../glossary.html#term-soft-deprecated) and does nothing.

    Prior to Python 3.13, this function would copy the [`f_locals`](../reference/datamodel.html#frame.f_locals "frame.f_locals")
    attribute of *f* to the internal âfastâ array of local variables, allowing
    changes in frame objects to be visible to the interpreter. If *clear* was
    true, this function would process variables that were unset in the locals
    dictionary.

    Changed in version 3.13: This function now does nothing.

void PyFrame\_FastToLocals([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*f)[Â¶](#c.PyFrame_FastToLocals "Link to this definition")
:   This function is [soft deprecated](../glossary.html#term-soft-deprecated) and does nothing.

    Prior to Python 3.13, this function would copy the internal âfastâ array
    of local variables (which is used by the interpreter) to the
    [`f_locals`](../reference/datamodel.html#frame.f_locals "frame.f_locals") attribute of *f*, allowing changes in local
    variables to be visible to frame objects.

    Changed in version 3.13: This function now does nothing.

int PyFrame\_FastToLocalsWithError([PyFrameObject](#c.PyFrameObject "PyFrameObject") \*f)[Â¶](#c.PyFrame_FastToLocalsWithError "Link to this definition")
:   This function is [soft deprecated](../glossary.html#term-soft-deprecated) and does nothing.

    Prior to Python 3.13, this function was similar to
    [`PyFrame_FastToLocals()`](#c.PyFrame_FastToLocals "PyFrame_FastToLocals"), but would return `0` on success, and
    `-1` with an exception set on failure.

    Changed in version 3.13: This function now does nothing.

See also

[**PEP 667**](https://peps.python.org/pep-0667/)

## Internal Frames[Â¶](#internal-frames "Link to this heading")

Unless using [**PEP 523**](https://peps.python.org/pep-0523/), you will not need this.

struct \_PyInterpreterFrame[Â¶](#c._PyInterpreterFrame "Link to this definition")
:   The interpreterâs internal frame representation.

    Added in version 3.11.

[PyObject](structures.html#c.PyObject "PyObject") \*PyUnstable\_InterpreterFrame\_GetCode(struct [\_PyInterpreterFrame](#c._PyInterpreterFrame "_PyInterpreterFrame") \*frame);[Â¶](#c.PyUnstable_InterpreterFrame_GetCode "Link to this definition")
:   *This is [Unstable API](stable.html#unstable-c-api). It may change without warning in minor releases.*

    > Return a [strong reference](../glossary.html#term-strong-reference) to the code object for the frame.

    Added in version 3.12.

int PyUnstable\_InterpreterFrame\_GetLasti(struct [\_PyInterpreterFrame](#c._PyInterpreterFrame "_PyInterpreterFrame") \*frame);[Â¶](#c.PyUnstable_InterpreterFrame_GetLasti "Link to this definition")
:   *This is [Unstable API](stable.html#unstable-c-api). It may change without warning in minor releases.*

    Return the byte offset into the last executed instruction.

    Added in version 3.12.

int PyUnstable\_InterpreterFrame\_GetLine(struct [\_PyInterpreterFrame](#c._PyInterpreterFrame "_PyInterpreterFrame") \*frame);[Â¶](#c.PyUnstable_InterpreterFrame_GetLine "Link to this definition")
:   *This is [Unstable API](stable.html#unstable-c-api). It may change without warning in minor releases.*

    Return the currently executing line number, or -1 if there is no line number.

    Added in version 3.12.
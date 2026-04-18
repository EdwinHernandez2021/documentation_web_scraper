# Profiling and tracing[Â¶](#profiling-and-tracing "Link to this heading")

The Python interpreter provides some low-level support for attaching profiling
and execution tracing facilities. These are used for profiling, debugging, and
coverage analysis tools.

This C interface allows the profiling or tracing code to avoid the overhead of
calling through Python-level callable objects, making a direct C function call
instead. The essential attributes of the facility have not changed; the
interface allows trace functions to be installed per-thread, and the basic
events reported to the trace function are the same as had been reported to the
Python-level trace functions in previous versions.

typedef int (\*Py\_tracefunc)([PyObject](structures.html#c.PyObject "PyObject") \*obj, [PyFrameObject](frame.html#c.PyFrameObject "PyFrameObject") \*frame, int what, [PyObject](structures.html#c.PyObject "PyObject") \*arg)[Â¶](#c.Py_tracefunc "Link to this definition")
:   The type of the trace function registered using [`PyEval_SetProfile()`](#c.PyEval_SetProfile "PyEval_SetProfile") and
    [`PyEval_SetTrace()`](#c.PyEval_SetTrace "PyEval_SetTrace"). The first parameter is the object passed to the
    registration function as *obj*, *frame* is the frame object to which the event
    pertains, *what* is one of the constants [`PyTrace_CALL`](#c.PyTrace_CALL "PyTrace_CALL"),
    [`PyTrace_EXCEPTION`](#c.PyTrace_EXCEPTION "PyTrace_EXCEPTION"), [`PyTrace_LINE`](#c.PyTrace_LINE "PyTrace_LINE"), [`PyTrace_RETURN`](#c.PyTrace_RETURN "PyTrace_RETURN"),
    [`PyTrace_C_CALL`](#c.PyTrace_C_CALL "PyTrace_C_CALL"), [`PyTrace_C_EXCEPTION`](#c.PyTrace_C_EXCEPTION "PyTrace_C_EXCEPTION"), [`PyTrace_C_RETURN`](#c.PyTrace_C_RETURN "PyTrace_C_RETURN"),
    or [`PyTrace_OPCODE`](#c.PyTrace_OPCODE "PyTrace_OPCODE"), and *arg* depends on the value of *what*:

    | Value of *what* | Meaning of *arg* |
    | --- | --- |
    | [`PyTrace_CALL`](#c.PyTrace_CALL "PyTrace_CALL") | Always [`Py_None`](none.html#c.Py_None "Py_None"). |
    | [`PyTrace_EXCEPTION`](#c.PyTrace_EXCEPTION "PyTrace_EXCEPTION") | Exception information as returned by [`sys.exc_info()`](../library/sys.html#sys.exc_info "sys.exc_info"). |
    | [`PyTrace_LINE`](#c.PyTrace_LINE "PyTrace_LINE") | Always [`Py_None`](none.html#c.Py_None "Py_None"). |
    | [`PyTrace_RETURN`](#c.PyTrace_RETURN "PyTrace_RETURN") | Value being returned to the caller, or `NULL` if caused by an exception. |
    | [`PyTrace_C_CALL`](#c.PyTrace_C_CALL "PyTrace_C_CALL") | Function object being called. |
    | [`PyTrace_C_EXCEPTION`](#c.PyTrace_C_EXCEPTION "PyTrace_C_EXCEPTION") | Function object being called. |
    | [`PyTrace_C_RETURN`](#c.PyTrace_C_RETURN "PyTrace_C_RETURN") | Function object being called. |
    | [`PyTrace_OPCODE`](#c.PyTrace_OPCODE "PyTrace_OPCODE") | Always [`Py_None`](none.html#c.Py_None "Py_None"). |

int PyTrace\_CALL[Â¶](#c.PyTrace_CALL "Link to this definition")
:   The value of the *what* parameter to a [`Py_tracefunc`](#c.Py_tracefunc "Py_tracefunc") function when a new
    call to a function or method is being reported, or a new entry into a generator.
    Note that the creation of the iterator for a generator function is not reported
    as there is no control transfer to the Python bytecode in the corresponding
    frame.

int PyTrace\_EXCEPTION[Â¶](#c.PyTrace_EXCEPTION "Link to this definition")
:   The value of the *what* parameter to a [`Py_tracefunc`](#c.Py_tracefunc "Py_tracefunc") function when an
    exception has been raised. The callback function is called with this value for
    *what* when after any bytecode is processed after which the exception becomes
    set within the frame being executed. The effect of this is that as exception
    propagation causes the Python stack to unwind, the callback is called upon
    return to each frame as the exception propagates. Only trace functions receive
    these events; they are not needed by the profiler.

int PyTrace\_LINE[Â¶](#c.PyTrace_LINE "Link to this definition")
:   The value passed as the *what* parameter to a [`Py_tracefunc`](#c.Py_tracefunc "Py_tracefunc") function
    (but not a profiling function) when a line-number event is being reported.
    It may be disabled for a frame by setting [`f_trace_lines`](../reference/datamodel.html#frame.f_trace_lines "frame.f_trace_lines") to
    *0* on that frame.

int PyTrace\_RETURN[Â¶](#c.PyTrace_RETURN "Link to this definition")
:   The value for the *what* parameter to [`Py_tracefunc`](#c.Py_tracefunc "Py_tracefunc") functions when a
    call is about to return.

int PyTrace\_C\_CALL[Â¶](#c.PyTrace_C_CALL "Link to this definition")
:   The value for the *what* parameter to [`Py_tracefunc`](#c.Py_tracefunc "Py_tracefunc") functions when a C
    function is about to be called.

int PyTrace\_C\_EXCEPTION[Â¶](#c.PyTrace_C_EXCEPTION "Link to this definition")
:   The value for the *what* parameter to [`Py_tracefunc`](#c.Py_tracefunc "Py_tracefunc") functions when a C
    function has raised an exception.

int PyTrace\_C\_RETURN[Â¶](#c.PyTrace_C_RETURN "Link to this definition")
:   The value for the *what* parameter to [`Py_tracefunc`](#c.Py_tracefunc "Py_tracefunc") functions when a C
    function has returned.

int PyTrace\_OPCODE[Â¶](#c.PyTrace_OPCODE "Link to this definition")
:   The value for the *what* parameter to [`Py_tracefunc`](#c.Py_tracefunc "Py_tracefunc") functions (but not
    profiling functions) when a new opcode is about to be executed. This event is
    not emitted by default: it must be explicitly requested by setting
    [`f_trace_opcodes`](../reference/datamodel.html#frame.f_trace_opcodes "frame.f_trace_opcodes") to *1* on the frame.

void PyEval\_SetProfile([Py\_tracefunc](#c.Py_tracefunc "Py_tracefunc") func, [PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyEval_SetProfile "Link to this definition")
:   Set the profiler function to *func*. The *obj* parameter is passed to the
    function as its first parameter, and may be any Python object, or `NULL`. If
    the profile function needs to maintain state, using a different value for *obj*
    for each thread provides a convenient and thread-safe place to store it. The
    profile function is called for all monitored events except [`PyTrace_LINE`](#c.PyTrace_LINE "PyTrace_LINE")
    [`PyTrace_OPCODE`](#c.PyTrace_OPCODE "PyTrace_OPCODE") and [`PyTrace_EXCEPTION`](#c.PyTrace_EXCEPTION "PyTrace_EXCEPTION").

    See also the [`sys.setprofile()`](../library/sys.html#sys.setprofile "sys.setprofile") function.

    The caller must have an [attached thread state](../glossary.html#term-attached-thread-state).

void PyEval\_SetProfileAllThreads([Py\_tracefunc](#c.Py_tracefunc "Py_tracefunc") func, [PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyEval_SetProfileAllThreads "Link to this definition")
:   Like [`PyEval_SetProfile()`](#c.PyEval_SetProfile "PyEval_SetProfile") but sets the profile function in all running threads
    belonging to the current interpreter instead of the setting it only on the current thread.

    The caller must have an [attached thread state](../glossary.html#term-attached-thread-state).

    As [`PyEval_SetProfile()`](#c.PyEval_SetProfile "PyEval_SetProfile"), this function ignores any exceptions raised while
    setting the profile functions in all threads.

Added in version 3.12.

void PyEval\_SetTrace([Py\_tracefunc](#c.Py_tracefunc "Py_tracefunc") func, [PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyEval_SetTrace "Link to this definition")
:   Set the tracing function to *func*. This is similar to
    [`PyEval_SetProfile()`](#c.PyEval_SetProfile "PyEval_SetProfile"), except the tracing function does receive line-number
    events and per-opcode events, but does not receive any event related to C function
    objects being called. Any trace function registered using [`PyEval_SetTrace()`](#c.PyEval_SetTrace "PyEval_SetTrace")
    will not receive [`PyTrace_C_CALL`](#c.PyTrace_C_CALL "PyTrace_C_CALL"), [`PyTrace_C_EXCEPTION`](#c.PyTrace_C_EXCEPTION "PyTrace_C_EXCEPTION") or
    [`PyTrace_C_RETURN`](#c.PyTrace_C_RETURN "PyTrace_C_RETURN") as a value for the *what* parameter.

    See also the [`sys.settrace()`](../library/sys.html#sys.settrace "sys.settrace") function.

    The caller must have an [attached thread state](../glossary.html#term-attached-thread-state).

void PyEval\_SetTraceAllThreads([Py\_tracefunc](#c.Py_tracefunc "Py_tracefunc") func, [PyObject](structures.html#c.PyObject "PyObject") \*obj)[Â¶](#c.PyEval_SetTraceAllThreads "Link to this definition")
:   Like [`PyEval_SetTrace()`](#c.PyEval_SetTrace "PyEval_SetTrace") but sets the tracing function in all running threads
    belonging to the current interpreter instead of the setting it only on the current thread.

    The caller must have an [attached thread state](../glossary.html#term-attached-thread-state).

    As [`PyEval_SetTrace()`](#c.PyEval_SetTrace "PyEval_SetTrace"), this function ignores any exceptions raised while
    setting the trace functions in all threads.

Added in version 3.12.

# Reference tracing[Â¶](#reference-tracing "Link to this heading")

Added in version 3.13.

typedef int (\*PyRefTracer)([PyObject](structures.html#c.PyObject "PyObject")\*, int event, void \*data)[Â¶](#c.PyRefTracer "Link to this definition")
:   The type of the trace function registered using [`PyRefTracer_SetTracer()`](#c.PyRefTracer_SetTracer "PyRefTracer_SetTracer").
    The first parameter is a Python object that has been just created (when **event**
    is set to [`PyRefTracer_CREATE`](#c.PyRefTracer_CREATE "PyRefTracer_CREATE")) or about to be destroyed (when **event**
    is set to [`PyRefTracer_DESTROY`](#c.PyRefTracer_DESTROY "PyRefTracer_DESTROY")). The **data** argument is the opaque pointer
    that was provided when `PyRefTracer_SetTracer()` was called.

    If a new tracing function is registered replacing the current one, a call to the
    trace function will be made with the object set to **NULL** and **event** set to
    [`PyRefTracer_TRACKER_REMOVED`](#c.PyRefTracer_TRACKER_REMOVED "PyRefTracer_TRACKER_REMOVED"). This will happen just before the new
    function is registered.

Added in version 3.13.

int PyRefTracer\_CREATE[Â¶](#c.PyRefTracer_CREATE "Link to this definition")
:   The value for the *event* parameter to [`PyRefTracer`](#c.PyRefTracer "PyRefTracer") functions when a Python
    object has been created.

int PyRefTracer\_DESTROY[Â¶](#c.PyRefTracer_DESTROY "Link to this definition")
:   The value for the *event* parameter to [`PyRefTracer`](#c.PyRefTracer "PyRefTracer") functions when a Python
    object has been destroyed.

int PyRefTracer\_TRACKER\_REMOVED[Â¶](#c.PyRefTracer_TRACKER_REMOVED "Link to this definition")
:   The value for the *event* parameter to [`PyRefTracer`](#c.PyRefTracer "PyRefTracer") functions when the
    current tracer is about to be replaced by a new one.

    Added in version 3.14.

int PyRefTracer\_SetTracer([PyRefTracer](#c.PyRefTracer "PyRefTracer") tracer, void \*data)[Â¶](#c.PyRefTracer_SetTracer "Link to this definition")
:   Register a reference tracer function. The function will be called when a new
    Python object has been created or when an object is going to be destroyed. If
    **data** is provided it must be an opaque pointer that will be provided when
    the tracer function is called. Return `0` on success. Set an exception and
    return `-1` on error.

    Note that tracer functions **must not** create Python objects inside or
    otherwise the call will be re-entrant. The tracer also **must not** clear
    any existing exception or set an exception. A [thread state](../glossary.html#term-thread-state) will be active
    every time the tracer function is called.

    There must be an [attached thread state](../glossary.html#term-attached-thread-state) when calling this function.

    If another tracer function was already registered, the old function will be
    called with **event** set to [`PyRefTracer_TRACKER_REMOVED`](#c.PyRefTracer_TRACKER_REMOVED "PyRefTracer_TRACKER_REMOVED") just before
    the new function is registered.

Added in version 3.13.

[PyRefTracer](#c.PyRefTracer "PyRefTracer") PyRefTracer\_GetTracer(void \*\*data)[Â¶](#c.PyRefTracer_GetTracer "Link to this definition")
:   Get the registered reference tracer function and the value of the opaque data
    pointer that was registered when [`PyRefTracer_SetTracer()`](#c.PyRefTracer_SetTracer "PyRefTracer_SetTracer") was called.
    If no tracer was registered this function will return NULL and will set the
    **data** pointer to NULL.

    There must be an [attached thread state](../glossary.html#term-attached-thread-state) when calling this function.

Added in version 3.13.
# Monitoring C API[Â¶](#monitoring-c-api "Link to this heading")

Added in version 3.13.

An extension may need to interact with the event monitoring system. Subscribing
to events and registering callbacks can be done via the Python API exposed in
[`sys.monitoring`](../library/sys.monitoring.html#module-sys.monitoring "sys.monitoring: Access and control event monitoring").

# Generating Execution Events[Â¶](#generating-execution-events "Link to this heading")

The functions below make it possible for an extension to fire monitoring
events as it emulates the execution of Python code. Each of these functions
accepts a `PyMonitoringState` struct which contains concise information
about the activation state of events, as well as the event arguments, which
include a `PyObject*` representing the code object, the instruction offset
and sometimes additional, event-specific arguments (see [`sys.monitoring`](../library/sys.monitoring.html#module-sys.monitoring "sys.monitoring: Access and control event monitoring")
for details about the signatures of the different event callbacks).
The `codelike` argument should be an instance of [`types.CodeType`](../library/types.html#types.CodeType "types.CodeType")
or of a type that emulates it.

The VM disables tracing when firing an event, so there is no need for user
code to do that.

Monitoring functions should not be called with an exception set,
except those listed below as working with the current exception.

type PyMonitoringState[Â¶](#c.PyMonitoringState "Link to this definition")
:   Representation of the state of an event type. It is allocated by the user
    while its contents are maintained by the monitoring API functions described below.

All of the functions below return 0 on success and -1 (with an exception set) on error.

See [`sys.monitoring`](../library/sys.monitoring.html#module-sys.monitoring "sys.monitoring: Access and control event monitoring") for descriptions of the events.

int PyMonitoring\_FirePyStartEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset)[Â¶](#c.PyMonitoring_FirePyStartEvent "Link to this definition")
:   Fire a `PY_START` event.

int PyMonitoring\_FirePyResumeEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset)[Â¶](#c.PyMonitoring_FirePyResumeEvent "Link to this definition")
:   Fire a `PY_RESUME` event.

int PyMonitoring\_FirePyReturnEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset, [PyObject](structures.html#c.PyObject "PyObject") \*retval)[Â¶](#c.PyMonitoring_FirePyReturnEvent "Link to this definition")
:   Fire a `PY_RETURN` event.

int PyMonitoring\_FirePyYieldEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset, [PyObject](structures.html#c.PyObject "PyObject") \*retval)[Â¶](#c.PyMonitoring_FirePyYieldEvent "Link to this definition")
:   Fire a `PY_YIELD` event.

int PyMonitoring\_FireCallEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset, [PyObject](structures.html#c.PyObject "PyObject") \*callable, [PyObject](structures.html#c.PyObject "PyObject") \*arg0)[Â¶](#c.PyMonitoring_FireCallEvent "Link to this definition")
:   Fire a `CALL` event.

int PyMonitoring\_FireLineEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset, int lineno)[Â¶](#c.PyMonitoring_FireLineEvent "Link to this definition")
:   Fire a `LINE` event.

int PyMonitoring\_FireJumpEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset, [PyObject](structures.html#c.PyObject "PyObject") \*target\_offset)[Â¶](#c.PyMonitoring_FireJumpEvent "Link to this definition")
:   Fire a `JUMP` event.

int PyMonitoring\_FireBranchLeftEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset, [PyObject](structures.html#c.PyObject "PyObject") \*target\_offset)[Â¶](#c.PyMonitoring_FireBranchLeftEvent "Link to this definition")
:   Fire a `BRANCH_LEFT` event.

int PyMonitoring\_FireBranchRightEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset, [PyObject](structures.html#c.PyObject "PyObject") \*target\_offset)[Â¶](#c.PyMonitoring_FireBranchRightEvent "Link to this definition")
:   Fire a `BRANCH_RIGHT` event.

int PyMonitoring\_FireCReturnEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset, [PyObject](structures.html#c.PyObject "PyObject") \*retval)[Â¶](#c.PyMonitoring_FireCReturnEvent "Link to this definition")
:   Fire a `C_RETURN` event.

int PyMonitoring\_FirePyThrowEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset)[Â¶](#c.PyMonitoring_FirePyThrowEvent "Link to this definition")
:   Fire a `PY_THROW` event with the current exception (as returned by
    [`PyErr_GetRaisedException()`](exceptions.html#c.PyErr_GetRaisedException "PyErr_GetRaisedException")).

int PyMonitoring\_FireRaiseEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset)[Â¶](#c.PyMonitoring_FireRaiseEvent "Link to this definition")
:   Fire a `RAISE` event with the current exception (as returned by
    [`PyErr_GetRaisedException()`](exceptions.html#c.PyErr_GetRaisedException "PyErr_GetRaisedException")).

int PyMonitoring\_FireCRaiseEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset)[Â¶](#c.PyMonitoring_FireCRaiseEvent "Link to this definition")
:   Fire a `C_RAISE` event with the current exception (as returned by
    [`PyErr_GetRaisedException()`](exceptions.html#c.PyErr_GetRaisedException "PyErr_GetRaisedException")).

int PyMonitoring\_FireReraiseEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset)[Â¶](#c.PyMonitoring_FireReraiseEvent "Link to this definition")
:   Fire a `RERAISE` event with the current exception (as returned by
    [`PyErr_GetRaisedException()`](exceptions.html#c.PyErr_GetRaisedException "PyErr_GetRaisedException")).

int PyMonitoring\_FireExceptionHandledEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset)[Â¶](#c.PyMonitoring_FireExceptionHandledEvent "Link to this definition")
:   Fire an `EXCEPTION_HANDLED` event with the current exception (as returned by
    [`PyErr_GetRaisedException()`](exceptions.html#c.PyErr_GetRaisedException "PyErr_GetRaisedException")).

int PyMonitoring\_FirePyUnwindEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset)[Â¶](#c.PyMonitoring_FirePyUnwindEvent "Link to this definition")
:   Fire a `PY_UNWIND` event with the current exception (as returned by
    [`PyErr_GetRaisedException()`](exceptions.html#c.PyErr_GetRaisedException "PyErr_GetRaisedException")).

int PyMonitoring\_FireStopIterationEvent([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state, [PyObject](structures.html#c.PyObject "PyObject") \*codelike, int32\_t offset, [PyObject](structures.html#c.PyObject "PyObject") \*value)[Â¶](#c.PyMonitoring_FireStopIterationEvent "Link to this definition")
:   Fire a `STOP_ITERATION` event. If `value` is an instance of [`StopIteration`](../library/exceptions.html#StopIteration "StopIteration"), it is used. Otherwise,
    a new `StopIteration` instance is created with `value` as its argument.

## Managing the Monitoring State[Â¶](#managing-the-monitoring-state "Link to this heading")

Monitoring states can be managed with the help of monitoring scopes. A scope
would typically correspond to a Python function.

int PyMonitoring\_EnterScope([PyMonitoringState](#c.PyMonitoringState "PyMonitoringState") \*state\_array, uint64\_t \*version, const uint8\_t \*event\_types, [Py\_ssize\_t](intro.html#c.Py_ssize_t "Py_ssize_t") length)[Â¶](#c.PyMonitoring_EnterScope "Link to this definition")
:   Enter a monitored scope. `event_types` is an array of the event IDs for
    events that may be fired from the scope. For example, the ID of a `PY_START`
    event is the value `PY_MONITORING_EVENT_PY_START`, which is numerically equal
    to the base-2 logarithm of `sys.monitoring.events.PY_START`.
    `state_array` is an array with a monitoring state entry for each event in
    `event_types`, it is allocated by the user but populated by
    `PyMonitoring_EnterScope()` with information about the activation state of
    the event. The size of `event_types` (and hence also of `state_array`)
    is given in `length`.

    The `version` argument is a pointer to a value which should be allocated
    by the user together with `state_array` and initialized to 0,
    and then set only by `PyMonitoring_EnterScope()` itself. It allows this
    function to determine whether event states have changed since the previous call,
    and to return quickly if they have not.

    The scopes referred to here are lexical scopes: a function, class or method.
    `PyMonitoring_EnterScope()` should be called whenever the lexical scope is
    entered. Scopes can be reentered, reusing the same *state\_array* and *version*,
    in situations like when emulating a recursive Python function. When a code-likeâs
    execution is paused, such as when emulating a generator, the scope needs to
    be exited and re-entered.

    The macros for *event\_types* are:

    | Macro | Event |
    | --- | --- |
    | PY\_MONITORING\_EVENT\_BRANCH\_LEFT[Â¶](#c.PY_MONITORING_EVENT_BRANCH_LEFT "Link to this definition") | [`BRANCH_LEFT`](../library/sys.monitoring.html#monitoring-event-BRANCH_LEFT) |
    | PY\_MONITORING\_EVENT\_BRANCH\_RIGHT[Â¶](#c.PY_MONITORING_EVENT_BRANCH_RIGHT "Link to this definition") | [`BRANCH_RIGHT`](../library/sys.monitoring.html#monitoring-event-BRANCH_RIGHT) |
    | PY\_MONITORING\_EVENT\_CALL[Â¶](#c.PY_MONITORING_EVENT_CALL "Link to this definition") | [`CALL`](../library/sys.monitoring.html#monitoring-event-CALL) |
    | PY\_MONITORING\_EVENT\_C\_RAISE[Â¶](#c.PY_MONITORING_EVENT_C_RAISE "Link to this definition") | [`C_RAISE`](../library/sys.monitoring.html#monitoring-event-C_RAISE) |
    | PY\_MONITORING\_EVENT\_C\_RETURN[Â¶](#c.PY_MONITORING_EVENT_C_RETURN "Link to this definition") | [`C_RETURN`](../library/sys.monitoring.html#monitoring-event-C_RETURN) |
    | PY\_MONITORING\_EVENT\_EXCEPTION\_HANDLED[Â¶](#c.PY_MONITORING_EVENT_EXCEPTION_HANDLED "Link to this definition") | [`EXCEPTION_HANDLED`](../library/sys.monitoring.html#monitoring-event-EXCEPTION_HANDLED) |
    | PY\_MONITORING\_EVENT\_INSTRUCTION[Â¶](#c.PY_MONITORING_EVENT_INSTRUCTION "Link to this definition") | [`INSTRUCTION`](../library/sys.monitoring.html#monitoring-event-INSTRUCTION) |
    | PY\_MONITORING\_EVENT\_JUMP[Â¶](#c.PY_MONITORING_EVENT_JUMP "Link to this definition") | [`JUMP`](../library/sys.monitoring.html#monitoring-event-JUMP) |
    | PY\_MONITORING\_EVENT\_LINE[Â¶](#c.PY_MONITORING_EVENT_LINE "Link to this definition") | [`LINE`](../library/sys.monitoring.html#monitoring-event-LINE) |
    | PY\_MONITORING\_EVENT\_PY\_RESUME[Â¶](#c.PY_MONITORING_EVENT_PY_RESUME "Link to this definition") | [`PY_RESUME`](../library/sys.monitoring.html#monitoring-event-PY_RESUME) |
    | PY\_MONITORING\_EVENT\_PY\_RETURN[Â¶](#c.PY_MONITORING_EVENT_PY_RETURN "Link to this definition") | [`PY_RETURN`](../library/sys.monitoring.html#monitoring-event-PY_RETURN) |
    | PY\_MONITORING\_EVENT\_PY\_START[Â¶](#c.PY_MONITORING_EVENT_PY_START "Link to this definition") | [`PY_START`](../library/sys.monitoring.html#monitoring-event-PY_START) |
    | PY\_MONITORING\_EVENT\_PY\_THROW[Â¶](#c.PY_MONITORING_EVENT_PY_THROW "Link to this definition") | [`PY_THROW`](../library/sys.monitoring.html#monitoring-event-PY_THROW) |
    | PY\_MONITORING\_EVENT\_PY\_UNWIND[Â¶](#c.PY_MONITORING_EVENT_PY_UNWIND "Link to this definition") | [`PY_UNWIND`](../library/sys.monitoring.html#monitoring-event-PY_UNWIND) |
    | PY\_MONITORING\_EVENT\_PY\_YIELD[Â¶](#c.PY_MONITORING_EVENT_PY_YIELD "Link to this definition") | [`PY_YIELD`](../library/sys.monitoring.html#monitoring-event-PY_YIELD) |
    | PY\_MONITORING\_EVENT\_RAISE[Â¶](#c.PY_MONITORING_EVENT_RAISE "Link to this definition") | [`RAISE`](../library/sys.monitoring.html#monitoring-event-RAISE) |
    | PY\_MONITORING\_EVENT\_RERAISE[Â¶](#c.PY_MONITORING_EVENT_RERAISE "Link to this definition") | [`RERAISE`](../library/sys.monitoring.html#monitoring-event-RERAISE) |
    | PY\_MONITORING\_EVENT\_STOP\_ITERATION[Â¶](#c.PY_MONITORING_EVENT_STOP_ITERATION "Link to this definition") | [`STOP_ITERATION`](../library/sys.monitoring.html#monitoring-event-STOP_ITERATION) |

int PyMonitoring\_ExitScope(void)[Â¶](#c.PyMonitoring_ExitScope "Link to this definition")
:   Exit the last scope that was entered with `PyMonitoring_EnterScope()`.

int PY\_MONITORING\_IS\_INSTRUMENTED\_EVENT(uint8\_t ev)[Â¶](#c.PY_MONITORING_IS_INSTRUMENTED_EVENT "Link to this definition")
:   Return true if the event corresponding to the event ID *ev* is
    a [local event](../library/sys.monitoring.html#monitoring-event-local).

    Added in version 3.13.

    Deprecated since version 3.14: This function is [soft deprecated](../glossary.html#term-soft-deprecated).
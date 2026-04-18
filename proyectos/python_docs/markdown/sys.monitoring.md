# `sys.monitoring` â Execution event monitoring[Â¶](#module-sys.monitoring "Link to this heading")

Added in version 3.12.

---

Note

`sys.monitoring` is a namespace within the [`sys`](sys.html#module-sys "sys: Access system-specific parameters and functions.") module,
not an independent module, and `import sys.monitoring` would fail
with a [`ModuleNotFoundError`](exceptions.html#ModuleNotFoundError "ModuleNotFoundError"). Instead, simply `import sys`
and then use `sys.monitoring`.

This namespace provides access to the functions and constants necessary to
activate and control event monitoring.

As programs execute, events occur that might be of interest to tools that
monitor execution. The `sys.monitoring` namespace provides means to
receive callbacks when events of interest occur.

The monitoring API consists of three components:

* [Tool identifiers](#tool-identifiers)
* [Events](#events)
* [Callbacks](#callbacks)

## Tool identifiers[Â¶](#tool-identifiers "Link to this heading")

A tool identifier is an integer and the associated name.
Tool identifiers are used to discourage tools from interfering with each
other and to allow multiple tools to operate at the same time.
Currently tools are completely independent and cannot be used to
monitor each other. This restriction may be lifted in the future.

Before registering or activating events, a tool should choose an identifier.
Identifiers are integers in the range 0 to 5 inclusive.

### Registering and using tools[Â¶](#registering-and-using-tools "Link to this heading")

sys.monitoring.use\_tool\_id(*tool\_id: [int](functions.html#int "int")*, *name: [str](stdtypes.html#str "str")*, */*) → [None](constants.html#None "None")[Â¶](#sys.monitoring.use_tool_id "Link to this definition")
:   Must be called before *tool\_id* can be used.
    *tool\_id* must be in the range 0 to 5 inclusive.
    Raises a [`ValueError`](exceptions.html#ValueError "ValueError") if *tool\_id* is in use.

sys.monitoring.clear\_tool\_id(*tool\_id: [int](functions.html#int "int")*, */*) → [None](constants.html#None "None")[Â¶](#sys.monitoring.clear_tool_id "Link to this definition")
:   Unregister all events and callback functions associated with *tool\_id*.

sys.monitoring.free\_tool\_id(*tool\_id: [int](functions.html#int "int")*, */*) → [None](constants.html#None "None")[Â¶](#sys.monitoring.free_tool_id "Link to this definition")
:   Should be called once a tool no longer requires *tool\_id*.
    Will call [`clear_tool_id()`](#sys.monitoring.clear_tool_id "sys.monitoring.clear_tool_id") before releasing *tool\_id*.

sys.monitoring.get\_tool(*tool\_id: [int](functions.html#int "int")*, */*) → [str](stdtypes.html#str "str") | [None](constants.html#None "None")[Â¶](#sys.monitoring.get_tool "Link to this definition")
:   Returns the name of the tool if *tool\_id* is in use,
    otherwise it returns `None`.
    *tool\_id* must be in the range 0 to 5 inclusive.

All IDs are treated the same by the VM with regard to events, but the
following IDs are pre-defined to make co-operation of tools easier:

```
sys.monitoring.DEBUGGER_ID = 0
sys.monitoring.COVERAGE_ID = 1
sys.monitoring.PROFILER_ID = 2
sys.monitoring.OPTIMIZER_ID = 5
```

## Events[Â¶](#events "Link to this heading")

The following events are supported:

sys.monitoring.events.BRANCH\_LEFT[Â¶](#monitoring-event-BRANCH_LEFT "Link to this definition")
:   A conditional branch goes left.

    It is up to the tool to determine how to present âleftâ and ârightâ branches.
    There is no guarantee which branch is âleftâ and which is ârightâ, except
    that it will be consistent for the duration of the program.

sys.monitoring.events.BRANCH\_RIGHT[Â¶](#monitoring-event-BRANCH_RIGHT "Link to this definition")
:   A conditional branch goes right.

sys.monitoring.events.CALL[Â¶](#monitoring-event-CALL "Link to this definition")
:   A call in Python code (event occurs before the call).

sys.monitoring.events.C\_RAISE[Â¶](#monitoring-event-C_RAISE "Link to this definition")
:   An exception raised from any callable, except for Python functions (event occurs after the exit).

sys.monitoring.events.C\_RETURN[Â¶](#monitoring-event-C_RETURN "Link to this definition")
:   Return from any callable, except for Python functions (event occurs after the return).

sys.monitoring.events.EXCEPTION\_HANDLED[Â¶](#monitoring-event-EXCEPTION_HANDLED "Link to this definition")
:   An exception is handled.

sys.monitoring.events.INSTRUCTION[Â¶](#monitoring-event-INSTRUCTION "Link to this definition")
:   A VM instruction is about to be executed.

sys.monitoring.events.JUMP[Â¶](#monitoring-event-JUMP "Link to this definition")
:   An unconditional jump in the control flow graph is made.

sys.monitoring.events.LINE[Â¶](#monitoring-event-LINE "Link to this definition")
:   An instruction is about to be executed that has a different line number from the preceding instruction.

sys.monitoring.events.PY\_RESUME[Â¶](#monitoring-event-PY_RESUME "Link to this definition")
:   Resumption of a Python function (for generator and coroutine functions), except for `throw()` calls.

sys.monitoring.events.PY\_RETURN[Â¶](#monitoring-event-PY_RETURN "Link to this definition")
:   Return from a Python function (occurs immediately before the return, the calleeâs frame will be on the stack).

sys.monitoring.events.PY\_START[Â¶](#monitoring-event-PY_START "Link to this definition")
:   Start of a Python function (occurs immediately after the call, the calleeâs frame will be on the stack)

sys.monitoring.events.PY\_THROW[Â¶](#monitoring-event-PY_THROW "Link to this definition")
:   A Python function is resumed by a `throw()` call.

sys.monitoring.events.PY\_UNWIND[Â¶](#monitoring-event-PY_UNWIND "Link to this definition")
:   Exit from a Python function during exception unwinding. This includes exceptions raised directly within the
    function and that are allowed to continue to propagate.

sys.monitoring.events.PY\_YIELD[Â¶](#monitoring-event-PY_YIELD "Link to this definition")
:   Yield from a Python function (occurs immediately before the yield, the calleeâs frame will be on the stack).

sys.monitoring.events.RAISE[Â¶](#monitoring-event-RAISE "Link to this definition")
:   An exception is raised, except those that cause a [`STOP_ITERATION`](#monitoring-event-STOP_ITERATION) event.

sys.monitoring.events.RERAISE[Â¶](#monitoring-event-RERAISE "Link to this definition")
:   An exception is re-raised, for example at the end of a [`finally`](../reference/compound_stmts.html#finally) block.

sys.monitoring.events.STOP\_ITERATION[Â¶](#monitoring-event-STOP_ITERATION "Link to this definition")
:   An artificial [`StopIteration`](exceptions.html#StopIteration "StopIteration") is raised; see [the STOP\_ITERATION event](#the-stop-iteration-event).

More events may be added in the future.

These events are attributes of the `sys.monitoring.events` namespace.
Each event is represented as a power-of-2 integer constant.
To define a set of events, simply bitwise OR the individual events together.
For example, to specify both [`PY_RETURN`](#monitoring-event-PY_RETURN) and [`PY_START`](#monitoring-event-PY_START)
events, use the expression `PY_RETURN | PY_START`.

sys.monitoring.events.NO\_EVENTS[Â¶](#monitoring-event-NO_EVENTS "Link to this definition")
:   An alias for `0` so users can do explicit comparisons like:

    ```
    if get_events(DEBUGGER_ID) == NO_EVENTS:
        ...
    ```

    Setting this event deactivates all events.

### Local events[Â¶](#local-events "Link to this heading")

Local events are associated with normal execution of the program and happen
at clearly defined locations. All local events can be disabled.
The local events are:

* [`PY_START`](#monitoring-event-PY_START)
* [`PY_RESUME`](#monitoring-event-PY_RESUME)
* [`PY_RETURN`](#monitoring-event-PY_RETURN)
* [`PY_YIELD`](#monitoring-event-PY_YIELD)
* [`CALL`](#monitoring-event-CALL)
* [`LINE`](#monitoring-event-LINE)
* [`INSTRUCTION`](#monitoring-event-INSTRUCTION)
* [`JUMP`](#monitoring-event-JUMP)
* [`BRANCH_LEFT`](#monitoring-event-BRANCH_LEFT)
* [`BRANCH_RIGHT`](#monitoring-event-BRANCH_RIGHT)
* [`STOP_ITERATION`](#monitoring-event-STOP_ITERATION)

### Deprecated event[Â¶](#deprecated-event "Link to this heading")

* `BRANCH`

The `BRANCH` event is deprecated in 3.14.
Using [`BRANCH_LEFT`](#monitoring-event-BRANCH_LEFT) and [`BRANCH_RIGHT`](#monitoring-event-BRANCH_RIGHT)
events will give much better performance as they can be disabled
independently.

### Ancillary events[Â¶](#ancillary-events "Link to this heading")

Ancillary events can be monitored like other events, but are controlled
by another event:

* [`C_RAISE`](#monitoring-event-C_RAISE)
* [`C_RETURN`](#monitoring-event-C_RETURN)

The [`C_RETURN`](#monitoring-event-C_RETURN) and [`C_RAISE`](#monitoring-event-C_RAISE) events
are controlled by the [`CALL`](#monitoring-event-CALL) event.
`C_RETURN` and `C_RAISE` events will only be
seen if the corresponding `CALL` event is being monitored.

### Other events[Â¶](#other-events "Link to this heading")

Other events are not necessarily tied to a specific location in the
program and cannot be individually disabled via [`DISABLE`](#sys.monitoring.DISABLE "sys.monitoring.DISABLE").

The other events that can be monitored are:

* [`PY_THROW`](#monitoring-event-PY_THROW)
* [`PY_UNWIND`](#monitoring-event-PY_UNWIND)
* [`RAISE`](#monitoring-event-RAISE)
* [`EXCEPTION_HANDLED`](#monitoring-event-EXCEPTION_HANDLED)

### The STOP\_ITERATION event[Â¶](#the-stop-iteration-event "Link to this heading")

[**PEP 380**](https://peps.python.org/pep-0380/#use-of-stopiteration-to-return-values)
specifies that a [`StopIteration`](exceptions.html#StopIteration "StopIteration") exception is raised when returning a value
from a generator or coroutine. However, this is a very inefficient way to
return a value, so some Python implementations, notably CPython 3.12+, do not
raise an exception unless it would be visible to other code.

To allow tools to monitor for real exceptions without slowing down generators
and coroutines, the [`STOP_ITERATION`](#monitoring-event-STOP_ITERATION) event is provided.
`STOP_ITERATION` can be locally disabled, unlike
[`RAISE`](#monitoring-event-RAISE).

Note that the [`STOP_ITERATION`](#monitoring-event-STOP_ITERATION) event and the
[`RAISE`](#monitoring-event-RAISE) event for a [`StopIteration`](exceptions.html#StopIteration "StopIteration") exception are
equivalent, and are treated as interchangeable when generating events.
Implementations will favor `STOP_ITERATION` for performance
reasons, but may generate a `RAISE` event with a
`StopIteration`.

## Turning events on and off[Â¶](#turning-events-on-and-off "Link to this heading")

In order to monitor an event, it must be turned on and a corresponding callback
must be registered. Events can be turned on or off by setting the events either
globally and/or for a particular code object. An event will trigger only once,
even if it is turned on both globally and locally.

### Setting events globally[Â¶](#setting-events-globally "Link to this heading")

Events can be controlled globally by modifying the set of events being monitored.

sys.monitoring.get\_events(*tool\_id: [int](functions.html#int "int")*, */*) → [int](functions.html#int "int")[Â¶](#sys.monitoring.get_events "Link to this definition")
:   Returns the `int` representing all the active events.

sys.monitoring.set\_events(*tool\_id: [int](functions.html#int "int")*, *event\_set: [int](functions.html#int "int")*, */*) → [None](constants.html#None "None")[Â¶](#sys.monitoring.set_events "Link to this definition")
:   Activates all events which are set in *event\_set*.
    Raises a [`ValueError`](exceptions.html#ValueError "ValueError") if *tool\_id* is not in use.

No events are active by default.

### Per code object events[Â¶](#per-code-object-events "Link to this heading")

Events can also be controlled on a per code object basis. The functions
defined below which accept a [`types.CodeType`](types.html#types.CodeType "types.CodeType") should be prepared
to accept a look-alike object from functions which are not defined
in Python (see [Monitoring C API](../c-api/monitoring.html#c-api-monitoring)).

sys.monitoring.get\_local\_events(*tool\_id: [int](functions.html#int "int")*, *code: [CodeType](types.html#types.CodeType "types.CodeType")*, */*) → [int](functions.html#int "int")[Â¶](#sys.monitoring.get_local_events "Link to this definition")
:   Returns all the [local events](#monitoring-event-local) for *code*

sys.monitoring.set\_local\_events(*tool\_id: [int](functions.html#int "int")*, *code: [CodeType](types.html#types.CodeType "types.CodeType")*, *event\_set: [int](functions.html#int "int")*, */*) → [None](constants.html#None "None")[Â¶](#sys.monitoring.set_local_events "Link to this definition")
:   Activates all the [local events](#monitoring-event-local) for *code*
    which are set in *event\_set*. Raises a [`ValueError`](exceptions.html#ValueError "ValueError") if *tool\_id* is not
    in use.

### Disabling events[Â¶](#disabling-events "Link to this heading")

sys.monitoring.DISABLE[Â¶](#sys.monitoring.DISABLE "Link to this definition")
:   A special value that can be returned from a callback function to disable
    events for the current code location.

[Local events](#monitoring-event-local) can be disabled for a specific code
location by returning [`sys.monitoring.DISABLE`](#sys.monitoring.DISABLE "sys.monitoring.DISABLE") from a callback function.
This does not change which events are set, or any other code locations for the
same event.

Disabling events for specific locations is very important for high
performance monitoring. For example, a program can be run under a
debugger with no overhead if the debugger disables all monitoring
except for a few breakpoints.

If [`DISABLE`](#sys.monitoring.DISABLE "sys.monitoring.DISABLE") is returned by a callback for a
[global event](#monitoring-event-global), [`ValueError`](exceptions.html#ValueError "ValueError") will be raised
by the interpreter in a non-specific location (that is, no traceback will be
provided).

sys.monitoring.restart\_events() → [None](constants.html#None "None")[Â¶](#sys.monitoring.restart_events "Link to this definition")
:   Enable all the events that were disabled by [`sys.monitoring.DISABLE`](#sys.monitoring.DISABLE "sys.monitoring.DISABLE")
    for all tools.

## Registering callback functions[Â¶](#registering-callback-functions "Link to this heading")

sys.monitoring.register\_callback(*tool\_id: [int](functions.html#int "int")*, *event: [int](functions.html#int "int")*, *func: [Callable](collections.abc.html#collections.abc.Callable "collections.abc.Callable") | [None](constants.html#None "None")*, */*) → [Callable](collections.abc.html#collections.abc.Callable "collections.abc.Callable") | [None](constants.html#None "None")[Â¶](#sys.monitoring.register_callback "Link to this definition")
:   Registers the callable *func* for the *event* with the given *tool\_id*

    If another callback was registered for the given *tool\_id* and *event*,
    it is unregistered and returned.
    Otherwise `register_callback()` returns `None`.

    Raises an [auditing event](sys.html#auditing) `sys.monitoring.register_callback` with argument `func`.

Functions can be unregistered by calling
`sys.monitoring.register_callback(tool_id, event, None)`.

Callback functions can be registered and unregistered at any time.

Callbacks are called only once regardless if the event is turned on both
globally and locally. As such, if an event could be turned on for both global
and local events by your code then the callback needs to be written to handle
either trigger.

### Callback function arguments[Â¶](#callback-function-arguments "Link to this heading")

sys.monitoring.MISSING[Â¶](#sys.monitoring.MISSING "Link to this definition")
:   A special value that is passed to a callback function to indicate
    that there are no arguments to the call.

When an active event occurs, the registered callback function is called.
Callback functions returning an object other than [`DISABLE`](#sys.monitoring.DISABLE "sys.monitoring.DISABLE") will have no effect.
Different events will provide the callback function with different arguments, as follows:

* [`PY_START`](#monitoring-event-PY_START) and [`PY_RESUME`](#monitoring-event-PY_RESUME):

  ```
  func(code: CodeType, instruction_offset: int) -> object
  ```
* [`PY_RETURN`](#monitoring-event-PY_RETURN) and [`PY_YIELD`](#monitoring-event-PY_YIELD):

  ```
  func(code: CodeType, instruction_offset: int, retval: object) -> object
  ```
* [`CALL`](#monitoring-event-CALL), [`C_RAISE`](#monitoring-event-C_RAISE) and [`C_RETURN`](#monitoring-event-C_RETURN)
  (*arg0* can be [`MISSING`](#sys.monitoring.MISSING "sys.monitoring.MISSING") specifically):

  ```
  func(code: CodeType, instruction_offset: int, callable: object, arg0: object) -> object
  ```

  *code* represents the code object where the call is being made, while
  *callable* is the object that is about to be called (and thus
  triggered the event).
  If there are no arguments, *arg0* is set to [`sys.monitoring.MISSING`](#sys.monitoring.MISSING "sys.monitoring.MISSING").

  For instance methods, *callable* will be the function object as found on the
  class with *arg0* set to the instance (i.e. the `self` argument to the
  method).
* [`RAISE`](#monitoring-event-RAISE), [`RERAISE`](#monitoring-event-RERAISE), [`EXCEPTION_HANDLED`](#monitoring-event-EXCEPTION_HANDLED),
  [`PY_UNWIND`](#monitoring-event-PY_UNWIND), [`PY_THROW`](#monitoring-event-PY_THROW) and [`STOP_ITERATION`](#monitoring-event-STOP_ITERATION):

  ```
  func(code: CodeType, instruction_offset: int, exception: BaseException) -> object
  ```
* [`LINE`](#monitoring-event-LINE):

  ```
  func(code: CodeType, line_number: int) -> object
  ```
* [`BRANCH_LEFT`](#monitoring-event-BRANCH_LEFT), [`BRANCH_RIGHT`](#monitoring-event-BRANCH_RIGHT) and [`JUMP`](#monitoring-event-JUMP):

  ```
  func(code: CodeType, instruction_offset: int, destination_offset: int) -> object
  ```

  Note that the *destination\_offset* is where the code will next execute.
* [`INSTRUCTION`](#monitoring-event-INSTRUCTION):

  ```
  func(code: CodeType, instruction_offset: int) -> object
  ```
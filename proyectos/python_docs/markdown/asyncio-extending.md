# Extending[Â¶](#extending "Link to this heading")

The main direction for [`asyncio`](asyncio.html#module-asyncio "asyncio: Asynchronous I/O.") extending is writing custom *event loop*
classes. Asyncio has helpers that could be used to simplify this task.

Note

Third-parties should reuse existing asyncio code with caution,
a new Python version is free to break backward compatibility
in *internal* part of API.

## Writing a Custom Event Loop[Â¶](#writing-a-custom-event-loop "Link to this heading")

[`asyncio.AbstractEventLoop`](asyncio-eventloop.html#asyncio.AbstractEventLoop "asyncio.AbstractEventLoop") declares very many methods. Implementing all them
from scratch is a tedious job.

A loop can get many common methods implementation for free by inheriting from
`asyncio.BaseEventLoop`.

In turn, the successor should implement a bunch of *private* methods declared but not
implemented in `asyncio.BaseEventLoop`.

For example, `loop.create_connection()` checks arguments, resolves DNS addresses, and
calls `loop._make_socket_transport()` that should be implemented by inherited class.
The `_make_socket_transport()` method is not documented and is considered as an
*internal* API.

## Future and Task private constructors[Â¶](#future-and-task-private-constructors "Link to this heading")

[`asyncio.Future`](asyncio-future.html#asyncio.Future "asyncio.Future") and [`asyncio.Task`](asyncio-task.html#asyncio.Task "asyncio.Task") should be never created directly,
please use corresponding [`loop.create_future()`](asyncio-eventloop.html#asyncio.loop.create_future "asyncio.loop.create_future") and [`loop.create_task()`](asyncio-eventloop.html#asyncio.loop.create_task "asyncio.loop.create_task"),
or [`asyncio.create_task()`](asyncio-task.html#asyncio.create_task "asyncio.create_task") factories instead.

However, third-party *event loops* may *reuse* built-in future and task implementations
for the sake of getting a complex and highly optimized code for free.

For this purpose the following, *private* constructors are listed:

Future.\_\_init\_\_(*\**, *loop=None*)[Â¶](#asyncio.Future.__init__ "Link to this definition")
:   Create a built-in future instance.

    *loop* is an optional event loop instance.

Task.\_\_init\_\_(*coro*, *\**, *loop=None*, *name=None*, *context=None*)[Â¶](#asyncio.Task.__init__ "Link to this definition")
:   Create a built-in task instance.

    *loop* is an optional event loop instance. The rest of arguments are described in
    [`loop.create_task()`](asyncio-eventloop.html#asyncio.loop.create_task "asyncio.loop.create_task") description.

    Changed in version 3.11: *context* argument is added.

## Task lifetime support[Â¶](#task-lifetime-support "Link to this heading")

A third party task implementation should call the following functions to keep a task
visible by [`asyncio.all_tasks()`](asyncio-task.html#asyncio.all_tasks "asyncio.all_tasks") and [`asyncio.current_task()`](asyncio-task.html#asyncio.current_task "asyncio.current_task"):

asyncio.\_register\_task(*task*)[Â¶](#asyncio._register_task "Link to this definition")
:   Register a new *task* as managed by *asyncio*.

    Call the function from a task constructor.

asyncio.\_unregister\_task(*task*)[Â¶](#asyncio._unregister_task "Link to this definition")
:   Unregister a *task* from *asyncio* internal structures.

    The function should be called when a task is about to finish.

asyncio.\_enter\_task(*loop*, *task*)[Â¶](#asyncio._enter_task "Link to this definition")
:   Switch the current task to the *task* argument.

    Call the function just before executing a portion of embedded *coroutine*
    ([`coroutine.send()`](../reference/datamodel.html#coroutine.send "coroutine.send") or [`coroutine.throw()`](../reference/datamodel.html#coroutine.throw "coroutine.throw")).

asyncio.\_leave\_task(*loop*, *task*)[Â¶](#asyncio._leave_task "Link to this definition")
:   Switch the current task back from *task* to `None`.

    Call the function just after [`coroutine.send()`](../reference/datamodel.html#coroutine.send "coroutine.send") or [`coroutine.throw()`](../reference/datamodel.html#coroutine.throw "coroutine.throw")
    execution.
# Exceptions[Â¶](#exceptions "Link to this heading")

**Source code:** [Lib/asyncio/exceptions.py](https://github.com/python/cpython/tree/3.14/Lib/asyncio/exceptions.py)

---

*exception* asyncio.TimeoutError[Â¶](#asyncio.TimeoutError "Link to this definition")
:   A deprecated alias of `TimeoutError`,
    raised when the operation has exceeded the given deadline.

    Changed in version 3.11: This class was made an alias of `TimeoutError`.

*exception* asyncio.CancelledError[Â¶](#asyncio.CancelledError "Link to this definition")
:   The operation has been cancelled.

    This exception can be caught to perform custom operations
    when asyncio Tasks are cancelled. In almost all situations the
    exception must be re-raised.

    Changed in version 3.8: `CancelledError` is now a subclass of [`BaseException`](exceptions.html#BaseException "BaseException") rather than [`Exception`](exceptions.html#Exception "Exception").

*exception* asyncio.InvalidStateError[Â¶](#asyncio.InvalidStateError "Link to this definition")
:   Invalid internal state of [`Task`](asyncio-task.html#asyncio.Task "asyncio.Task") or [`Future`](asyncio-future.html#asyncio.Future "asyncio.Future").

    Can be raised in situations like setting a result value for a
    *Future* object that already has a result value set.

*exception* asyncio.SendfileNotAvailableError[Â¶](#asyncio.SendfileNotAvailableError "Link to this definition")
:   The âsendfileâ syscall is not available for the given
    socket or file type.

    A subclass of [`RuntimeError`](exceptions.html#RuntimeError "RuntimeError").

*exception* asyncio.IncompleteReadError[Â¶](#asyncio.IncompleteReadError "Link to this definition")
:   The requested read operation did not complete fully.

    Raised by the [asyncio stream APIs](asyncio-stream.html#asyncio-streams).

    This exception is a subclass of [`EOFError`](exceptions.html#EOFError "EOFError").

    expected[Â¶](#asyncio.IncompleteReadError.expected "Link to this definition")
    :   The total number ([`int`](functions.html#int "int")) of expected bytes.

    partial[Â¶](#asyncio.IncompleteReadError.partial "Link to this definition")
    :   A string of [`bytes`](stdtypes.html#bytes "bytes") read before the end of stream was reached.

*exception* asyncio.LimitOverrunError[Â¶](#asyncio.LimitOverrunError "Link to this definition")
:   Reached the buffer size limit while looking for a separator.

    Raised by the [asyncio stream APIs](asyncio-stream.html#asyncio-streams).

    consumed[Â¶](#asyncio.LimitOverrunError.consumed "Link to this definition")
    :   The total number of to be consumed bytes.
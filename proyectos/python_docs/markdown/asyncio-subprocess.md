# Subprocesses[Â¶](#subprocesses "Link to this heading")

**Source code:** [Lib/asyncio/subprocess.py](https://github.com/python/cpython/tree/3.14/Lib/asyncio/subprocess.py),
[Lib/asyncio/base\_subprocess.py](https://github.com/python/cpython/tree/3.14/Lib/asyncio/base_subprocess.py)

---

This section describes high-level async/await asyncio APIs to
create and manage subprocesses.

Hereâs an example of how asyncio can run a shell command and
obtain its result:

```
import asyncio

async def run(cmd):
    proc = await asyncio.create_subprocess_shell(
        cmd,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE)

    stdout, stderr = await proc.communicate()

    print(f'[{cmd!r} exited with {proc.returncode}]')
    if stdout:
        print(f'[stdout]\n{stdout.decode()}')
    if stderr:
        print(f'[stderr]\n{stderr.decode()}')

asyncio.run(run('ls /zzz'))
```

will print:

```
['ls /zzz' exited with 1]
[stderr]
ls: /zzz: No such file or directory
```

Because all asyncio subprocess functions are asynchronous and asyncio
provides many tools to work with such functions, it is easy to execute
and monitor multiple subprocesses in parallel. It is indeed trivial
to modify the above example to run several commands simultaneously:

```
async def main():
    await asyncio.gather(
        run('ls /zzz'),
        run('sleep 1; echo "hello"'))

asyncio.run(main())
```

See also the [Examples](#examples) subsection.

## Creating Subprocesses[Â¶](#creating-subprocesses "Link to this heading")

*async* asyncio.create\_subprocess\_exec(*program*, *\*args*, *stdin=None*, *stdout=None*, *stderr=None*, *limit=None*, *\*\*kwds*)[Â¶](#asyncio.create_subprocess_exec "Link to this definition")
:   Create a subprocess.

    The *limit* argument sets the buffer limit for [`StreamReader`](asyncio-stream.html#asyncio.StreamReader "asyncio.StreamReader")
    wrappers for [`stdout`](#asyncio.subprocess.Process.stdout "asyncio.subprocess.Process.stdout") and [`stderr`](#asyncio.subprocess.Process.stderr "asyncio.subprocess.Process.stderr")
    (if [`subprocess.PIPE`](subprocess.html#subprocess.PIPE "subprocess.PIPE") is passed to *stdout* and *stderr* arguments).

    Return a [`Process`](#asyncio.subprocess.Process "asyncio.subprocess.Process") instance.

    See the documentation of [`loop.subprocess_exec()`](asyncio-eventloop.html#asyncio.loop.subprocess_exec "asyncio.loop.subprocess_exec") for other
    parameters.

    If the process object is garbage collected while the process is still
    running, the child process will be killed.

    Changed in version 3.10: Removed the *loop* parameter.

*async* asyncio.create\_subprocess\_shell(*cmd*, *stdin=None*, *stdout=None*, *stderr=None*, *limit=None*, *\*\*kwds*)[Â¶](#asyncio.create_subprocess_shell "Link to this definition")
:   Run the *cmd* shell command.

    The *limit* argument sets the buffer limit for [`StreamReader`](asyncio-stream.html#asyncio.StreamReader "asyncio.StreamReader")
    wrappers for [`stdout`](#asyncio.subprocess.Process.stdout "asyncio.subprocess.Process.stdout") and [`stderr`](#asyncio.subprocess.Process.stderr "asyncio.subprocess.Process.stderr")
    (if [`subprocess.PIPE`](subprocess.html#subprocess.PIPE "subprocess.PIPE") is passed to *stdout* and *stderr* arguments).

    Return a [`Process`](#asyncio.subprocess.Process "asyncio.subprocess.Process") instance.

    See the documentation of [`loop.subprocess_shell()`](asyncio-eventloop.html#asyncio.loop.subprocess_shell "asyncio.loop.subprocess_shell") for other
    parameters.

    If the process object is garbage collected while the process is still
    running, the child process will be killed.

    Important

    It is the applicationâs responsibility to ensure that all whitespace and
    special characters are quoted appropriately to avoid [shell injection](https://en.wikipedia.org/wiki/Shell_injection#Shell_injection)
    vulnerabilities. The [`shlex.quote()`](shlex.html#shlex.quote "shlex.quote") function can be used to properly
    escape whitespace and special shell characters in strings that are going
    to be used to construct shell commands.

    Changed in version 3.10: Removed the *loop* parameter.

Note

Subprocesses are available for Windows if a [`ProactorEventLoop`](asyncio-eventloop.html#asyncio.ProactorEventLoop "asyncio.ProactorEventLoop") is
used. See [Subprocess Support on Windows](asyncio-platforms.html#asyncio-windows-subprocess)
for details.

See also

asyncio also has the following *low-level* APIs to work with subprocesses:
[`loop.subprocess_exec()`](asyncio-eventloop.html#asyncio.loop.subprocess_exec "asyncio.loop.subprocess_exec"), [`loop.subprocess_shell()`](asyncio-eventloop.html#asyncio.loop.subprocess_shell "asyncio.loop.subprocess_shell"),
[`loop.connect_read_pipe()`](asyncio-eventloop.html#asyncio.loop.connect_read_pipe "asyncio.loop.connect_read_pipe"), [`loop.connect_write_pipe()`](asyncio-eventloop.html#asyncio.loop.connect_write_pipe "asyncio.loop.connect_write_pipe"),
as well as the [Subprocess Transports](asyncio-protocol.html#asyncio-subprocess-transports)
and [Subprocess Protocols](asyncio-protocol.html#asyncio-subprocess-protocols).

## Constants[Â¶](#constants "Link to this heading")

asyncio.subprocess.PIPE[Â¶](#asyncio.subprocess.PIPE "Link to this definition")
:   Can be passed to the *stdin*, *stdout* or *stderr* parameters.

    If *PIPE* is passed to *stdin* argument, the
    [`Process.stdin`](#asyncio.subprocess.Process.stdin "asyncio.subprocess.Process.stdin") attribute
    will point to a [`StreamWriter`](asyncio-stream.html#asyncio.StreamWriter "asyncio.StreamWriter") instance.

    If *PIPE* is passed to *stdout* or *stderr* arguments, the
    [`Process.stdout`](#asyncio.subprocess.Process.stdout "asyncio.subprocess.Process.stdout") and
    [`Process.stderr`](#asyncio.subprocess.Process.stderr "asyncio.subprocess.Process.stderr")
    attributes will point to [`StreamReader`](asyncio-stream.html#asyncio.StreamReader "asyncio.StreamReader") instances.

asyncio.subprocess.STDOUT[Â¶](#asyncio.subprocess.STDOUT "Link to this definition")
:   Special value that can be used as the *stderr* argument and indicates
    that standard error should be redirected into standard output.

asyncio.subprocess.DEVNULL[Â¶](#asyncio.subprocess.DEVNULL "Link to this definition")
:   Special value that can be used as the *stdin*, *stdout* or *stderr* argument
    to process creation functions. It indicates that the special file
    [`os.devnull`](os.html#os.devnull "os.devnull") will be used for the corresponding subprocess stream.

## Interacting with Subprocesses[Â¶](#interacting-with-subprocesses "Link to this heading")

Both [`create_subprocess_exec()`](#asyncio.create_subprocess_exec "asyncio.create_subprocess_exec") and [`create_subprocess_shell()`](#asyncio.create_subprocess_shell "asyncio.create_subprocess_shell")
functions return instances of the *Process* class. *Process* is a high-level
wrapper that allows communicating with subprocesses and watching for
their completion.

*class* asyncio.subprocess.Process[Â¶](#asyncio.subprocess.Process "Link to this definition")
:   An object that wraps OS processes created by the
    [`create_subprocess_exec()`](#asyncio.create_subprocess_exec "asyncio.create_subprocess_exec") and [`create_subprocess_shell()`](#asyncio.create_subprocess_shell "asyncio.create_subprocess_shell")
    functions.

    This class is designed to have a similar API to the
    [`subprocess.Popen`](subprocess.html#subprocess.Popen "subprocess.Popen") class, but there are some
    notable differences:

    * unlike Popen, Process instances do not have an equivalent to
      the [`poll()`](subprocess.html#subprocess.Popen.poll "subprocess.Popen.poll") method;
    * the [`communicate()`](#asyncio.subprocess.Process.communicate "asyncio.subprocess.Process.communicate") and
      [`wait()`](#asyncio.subprocess.Process.wait "asyncio.subprocess.Process.wait") methods donât have a
      *timeout* parameter: use the [`wait_for()`](asyncio-task.html#asyncio.wait_for "asyncio.wait_for") function;
    * the [`Process.wait()`](#asyncio.subprocess.Process.wait "asyncio.subprocess.Process.wait") method
      is asynchronous, whereas [`subprocess.Popen.wait()`](subprocess.html#subprocess.Popen.wait "subprocess.Popen.wait") method
      is implemented as a blocking busy loop;
    * the *universal\_newlines* parameter is not supported.

    This class is [not thread safe](asyncio-dev.html#asyncio-multithreading).

    See also the [Subprocess and Threads](#asyncio-subprocess-threads)
    section.

    *async* wait()[Â¶](#asyncio.subprocess.Process.wait "Link to this definition")
    :   Wait for the child process to terminate.

        Set and return the [`returncode`](#asyncio.subprocess.Process.returncode "asyncio.subprocess.Process.returncode") attribute.

        Note

        This method can deadlock when using `stdout=PIPE` or
        `stderr=PIPE` and the child process generates so much output
        that it blocks waiting for the OS pipe buffer to accept
        more data. Use the [`communicate()`](#asyncio.subprocess.Process.communicate "asyncio.subprocess.Process.communicate") method when using pipes
        to avoid this condition.

    *async* communicate(*input=None*)[Â¶](#asyncio.subprocess.Process.communicate "Link to this definition")
    :   Interact with process:

        1. send data to *stdin* (if *input* is not `None`);
        2. closes *stdin*;
        3. read data from *stdout* and *stderr*, until EOF is reached;
        4. wait for process to terminate.

        The optional *input* argument is the data ([`bytes`](stdtypes.html#bytes "bytes") object)
        that will be sent to the child process.

        Return a tuple `(stdout_data, stderr_data)`.

        If either [`BrokenPipeError`](exceptions.html#BrokenPipeError "BrokenPipeError") or [`ConnectionResetError`](exceptions.html#ConnectionResetError "ConnectionResetError")
        exception is raised when writing *input* into *stdin*, the
        exception is ignored. This condition occurs when the process
        exits before all data are written into *stdin*.

        If it is desired to send data to the processâ *stdin*,
        the process needs to be created with `stdin=PIPE`. Similarly,
        to get anything other than `None` in the result tuple, the
        process has to be created with `stdout=PIPE` and/or
        `stderr=PIPE` arguments.

        Note, that the data read is buffered in memory, so do not use
        this method if the data size is large or unlimited.

        Changed in version 3.12: *stdin* gets closed when `input=None` too.

    send\_signal(*signal*)[Â¶](#asyncio.subprocess.Process.send_signal "Link to this definition")
    :   Sends the signal *signal* to the child process.

        Note

        On Windows, [`SIGTERM`](signal.html#signal.SIGTERM "signal.SIGTERM") is an alias for [`terminate()`](#asyncio.subprocess.Process.terminate "asyncio.subprocess.Process.terminate").
        `CTRL_C_EVENT` and `CTRL_BREAK_EVENT` can be sent to processes
        started with a *creationflags* parameter which includes
        `CREATE_NEW_PROCESS_GROUP`.

    terminate()[Â¶](#asyncio.subprocess.Process.terminate "Link to this definition")
    :   Stop the child process.

        On POSIX systems this method sends [`SIGTERM`](signal.html#signal.SIGTERM "signal.SIGTERM") to the
        child process.

        On Windows the Win32 API function `TerminateProcess()` is
        called to stop the child process.

    kill()[Â¶](#asyncio.subprocess.Process.kill "Link to this definition")
    :   Kill the child process.

        On POSIX systems this method sends [`SIGKILL`](signal.html#signal.SIGKILL "signal.SIGKILL") to the child
        process.

        On Windows this method is an alias for [`terminate()`](#asyncio.subprocess.Process.terminate "asyncio.subprocess.Process.terminate").

    stdin[Â¶](#asyncio.subprocess.Process.stdin "Link to this definition")
    :   Standard input stream ([`StreamWriter`](asyncio-stream.html#asyncio.StreamWriter "asyncio.StreamWriter")) or `None`
        if the process was created with `stdin=None`.

    stdout[Â¶](#asyncio.subprocess.Process.stdout "Link to this definition")
    :   Standard output stream ([`StreamReader`](asyncio-stream.html#asyncio.StreamReader "asyncio.StreamReader")) or `None`
        if the process was created with `stdout=None`.

    stderr[Â¶](#asyncio.subprocess.Process.stderr "Link to this definition")
    :   Standard error stream ([`StreamReader`](asyncio-stream.html#asyncio.StreamReader "asyncio.StreamReader")) or `None`
        if the process was created with `stderr=None`.

    Warning

    Use the [`communicate()`](#asyncio.subprocess.Process.communicate "asyncio.subprocess.Process.communicate") method rather than
    [`process.stdin.write()`](#asyncio.subprocess.Process.stdin "asyncio.subprocess.Process.stdin"),
    [`await process.stdout.read()`](#asyncio.subprocess.Process.stdout "asyncio.subprocess.Process.stdout") or
    [`await process.stderr.read()`](#asyncio.subprocess.Process.stderr "asyncio.subprocess.Process.stderr").
    This avoids deadlocks due to streams pausing reading or writing
    and blocking the child process.

    pid[Â¶](#asyncio.subprocess.Process.pid "Link to this definition")
    :   Process identification number (PID).

        Note that for processes created by the [`create_subprocess_shell()`](#asyncio.create_subprocess_shell "asyncio.create_subprocess_shell")
        function, this attribute is the PID of the spawned shell.

    returncode[Â¶](#asyncio.subprocess.Process.returncode "Link to this definition")
    :   Return code of the process when it exits.

        A `None` value indicates that the process has not terminated yet.

        For processes created with [`create_subprocess_exec()`](#asyncio.create_subprocess_exec "asyncio.create_subprocess_exec"), a negative
        value `-N` indicates that the child was terminated by signal `N`
        (POSIX only).

        For processes created with [`create_subprocess_shell()`](#asyncio.create_subprocess_shell "asyncio.create_subprocess_shell"), the
        return code reflects the exit status of the shell itself (e.g. `/bin/sh`),
        which may map signals to codes such as `128+N`. See the
        documentation of the shell (for example, the Bash manualâs Exit Status)
        for details.

### Subprocess and Threads[Â¶](#subprocess-and-threads "Link to this heading")

Standard asyncio event loop supports running subprocesses from different threads by
default.

On Windows subprocesses are provided by [`ProactorEventLoop`](asyncio-eventloop.html#asyncio.ProactorEventLoop "asyncio.ProactorEventLoop") only (default),
[`SelectorEventLoop`](asyncio-eventloop.html#asyncio.SelectorEventLoop "asyncio.SelectorEventLoop") has no subprocess support.

Note that alternative event loop implementations might have own limitations;
please refer to their documentation.

See also

The [Concurrency and multithreading in asyncio](asyncio-dev.html#asyncio-multithreading) section.

### Examples[Â¶](#examples "Link to this heading")

An example using the [`Process`](#asyncio.subprocess.Process "asyncio.subprocess.Process") class to
control a subprocess and the [`StreamReader`](asyncio-stream.html#asyncio.StreamReader "asyncio.StreamReader") class to read from
its standard output.

The subprocess is created by the [`create_subprocess_exec()`](#asyncio.create_subprocess_exec "asyncio.create_subprocess_exec")
function:

```
import asyncio
import sys

async def get_date():
    code = 'import datetime as dt; print(dt.datetime.now())'

    # Create the subprocess; redirect the standard output
    # into a pipe.
    proc = await asyncio.create_subprocess_exec(
        sys.executable, '-c', code,
        stdout=asyncio.subprocess.PIPE)

    # Read one line of output.
    data = await proc.stdout.readline()
    line = data.decode('ascii').rstrip()

    # Wait for the subprocess exit.
    await proc.wait()
    return line

date = asyncio.run(get_date())
print(f"Current date: {date}")
```

See also the [same example](asyncio-protocol.html#asyncio-example-subprocess-proto)
written using low-level APIs.
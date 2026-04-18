# Transports and Protocols[Â¶](#transports-and-protocols "Link to this heading")

Preface

Transports and Protocols are used by the **low-level** event loop
APIs such as [`loop.create_connection()`](asyncio-eventloop.html#asyncio.loop.create_connection "asyncio.loop.create_connection"). They use
callback-based programming style and enable high-performance
implementations of network or IPC protocols (e.g. HTTP).

Essentially, transports and protocols should only be used in
libraries and frameworks and never in high-level asyncio
applications.

This documentation page covers both [Transports](#transports) and [Protocols](#protocols).

Introduction

At the highest level, the transport is concerned with *how* bytes
are transmitted, while the protocol determines *which* bytes to
transmit (and to some extent when).

A different way of saying the same thing: a transport is an
abstraction for a socket (or similar I/O endpoint) while a protocol
is an abstraction for an application, from the transportâs point
of view.

Yet another view is the transport and protocol interfaces
together define an abstract interface for using network I/O and
interprocess I/O.

There is always a 1:1 relationship between transport and protocol
objects: the protocol calls transport methods to send data,
while the transport calls protocol methods to pass it data that
has been received.

Most of connection oriented event loop methods
(such as [`loop.create_connection()`](asyncio-eventloop.html#asyncio.loop.create_connection "asyncio.loop.create_connection")) usually accept a
*protocol\_factory* argument used to create a *Protocol* object
for an accepted connection, represented by a *Transport* object.
Such methods usually return a tuple of `(transport, protocol)`.

Contents

This documentation page contains the following sections:

* The [Transports](#transports) section documents asyncio [`BaseTransport`](#asyncio.BaseTransport "asyncio.BaseTransport"),
  [`ReadTransport`](#asyncio.ReadTransport "asyncio.ReadTransport"), [`WriteTransport`](#asyncio.WriteTransport "asyncio.WriteTransport"), [`Transport`](#asyncio.Transport "asyncio.Transport"),
  [`DatagramTransport`](#asyncio.DatagramTransport "asyncio.DatagramTransport"), and [`SubprocessTransport`](#asyncio.SubprocessTransport "asyncio.SubprocessTransport")
  classes.
* The [Protocols](#protocols) section documents asyncio [`BaseProtocol`](#asyncio.BaseProtocol "asyncio.BaseProtocol"),
  [`Protocol`](#asyncio.Protocol "asyncio.Protocol"), [`BufferedProtocol`](#asyncio.BufferedProtocol "asyncio.BufferedProtocol"),
  [`DatagramProtocol`](#asyncio.DatagramProtocol "asyncio.DatagramProtocol"), and [`SubprocessProtocol`](#asyncio.SubprocessProtocol "asyncio.SubprocessProtocol") classes.
* The [Examples](#examples) section showcases how to work with transports,
  protocols, and low-level event loop APIs.

## Transports[Â¶](#transports "Link to this heading")

**Source code:** [Lib/asyncio/transports.py](https://github.com/python/cpython/tree/3.14/Lib/asyncio/transports.py)

---

Transports are classes provided by [`asyncio`](asyncio.html#module-asyncio "asyncio: Asynchronous I/O.") in order to abstract
various kinds of communication channels.

Transport objects are always instantiated by an
[asyncio event loop](asyncio-eventloop.html#asyncio-event-loop).

asyncio implements transports for TCP, UDP, SSL, and subprocess pipes.
The methods available on a transport depend on the transportâs kind.

The transport classes are [not thread safe](asyncio-dev.html#asyncio-multithreading).

### Transports Hierarchy[Â¶](#transports-hierarchy "Link to this heading")

*class* asyncio.BaseTransport[Â¶](#asyncio.BaseTransport "Link to this definition")
:   Base class for all transports. Contains methods that all
    asyncio transports share.

*class* asyncio.WriteTransport(*BaseTransport*)[Â¶](#asyncio.WriteTransport "Link to this definition")
:   A base transport for write-only connections.

    Instances of the *WriteTransport* class are returned from
    the [`loop.connect_write_pipe()`](asyncio-eventloop.html#asyncio.loop.connect_write_pipe "asyncio.loop.connect_write_pipe") event loop method and
    are also used by subprocess-related methods like
    [`loop.subprocess_exec()`](asyncio-eventloop.html#asyncio.loop.subprocess_exec "asyncio.loop.subprocess_exec").

*class* asyncio.ReadTransport(*BaseTransport*)[Â¶](#asyncio.ReadTransport "Link to this definition")
:   A base transport for read-only connections.

    Instances of the *ReadTransport* class are returned from
    the [`loop.connect_read_pipe()`](asyncio-eventloop.html#asyncio.loop.connect_read_pipe "asyncio.loop.connect_read_pipe") event loop method and
    are also used by subprocess-related methods like
    [`loop.subprocess_exec()`](asyncio-eventloop.html#asyncio.loop.subprocess_exec "asyncio.loop.subprocess_exec").

*class* asyncio.Transport(*WriteTransport*, *ReadTransport*)[Â¶](#asyncio.Transport "Link to this definition")
:   Interface representing a bidirectional transport, such as a
    TCP connection.

    The user does not instantiate a transport directly; they call a
    utility function, passing it a protocol factory and other
    information necessary to create the transport and protocol.

    Instances of the *Transport* class are returned from or used by
    event loop methods like [`loop.create_connection()`](asyncio-eventloop.html#asyncio.loop.create_connection "asyncio.loop.create_connection"),
    [`loop.create_unix_connection()`](asyncio-eventloop.html#asyncio.loop.create_unix_connection "asyncio.loop.create_unix_connection"),
    [`loop.create_server()`](asyncio-eventloop.html#asyncio.loop.create_server "asyncio.loop.create_server"), [`loop.sendfile()`](asyncio-eventloop.html#asyncio.loop.sendfile "asyncio.loop.sendfile"), etc.

*class* asyncio.DatagramTransport(*BaseTransport*)[Â¶](#asyncio.DatagramTransport "Link to this definition")
:   A transport for datagram (UDP) connections.

    Instances of the *DatagramTransport* class are returned from
    the [`loop.create_datagram_endpoint()`](asyncio-eventloop.html#asyncio.loop.create_datagram_endpoint "asyncio.loop.create_datagram_endpoint") event loop method.

*class* asyncio.SubprocessTransport(*BaseTransport*)[Â¶](#asyncio.SubprocessTransport "Link to this definition")
:   An abstraction to represent a connection between a parent and its
    child OS process.

    Instances of the *SubprocessTransport* class are returned from
    event loop methods [`loop.subprocess_shell()`](asyncio-eventloop.html#asyncio.loop.subprocess_shell "asyncio.loop.subprocess_shell") and
    [`loop.subprocess_exec()`](asyncio-eventloop.html#asyncio.loop.subprocess_exec "asyncio.loop.subprocess_exec").

### Base Transport[Â¶](#base-transport "Link to this heading")

BaseTransport.close()[Â¶](#asyncio.BaseTransport.close "Link to this definition")
:   Close the transport.

    If the transport has a buffer for outgoing
    data, buffered data will be flushed asynchronously. No more data
    will be received. After all buffered data is flushed, the
    protocolâs [`protocol.connection_lost()`](#asyncio.BaseProtocol.connection_lost "asyncio.BaseProtocol.connection_lost") method will be called with
    [`None`](constants.html#None "None") as its argument. The transport should not be
    used once it is closed.

BaseTransport.is\_closing()[Â¶](#asyncio.BaseTransport.is_closing "Link to this definition")
:   Return `True` if the transport is closing or is closed.

BaseTransport.get\_extra\_info(*name*, *default=None*)[Â¶](#asyncio.BaseTransport.get_extra_info "Link to this definition")
:   Return information about the transport or underlying resources
    it uses.

    *name* is a string representing the piece of transport-specific
    information to get.

    *default* is the value to return if the information is not
    available, or if the transport does not support querying it
    with the given third-party event loop implementation or on the
    current platform.

    For example, the following code attempts to get the underlying
    socket object of the transport:

    ```
    sock = transport.get_extra_info('socket')
    if sock is not None:
        print(sock.getsockopt(...))
    ```

    Categories of information that can be queried on some transports:

    * socket:

      + `'peername'`: the remote address to which the socket is
        connected, result of [`socket.socket.getpeername()`](socket.html#socket.socket.getpeername "socket.socket.getpeername")
        (`None` on error)
      + `'socket'`: [`socket.socket`](socket.html#socket.socket "socket.socket") instance
      + `'sockname'`: the socketâs own address,
        result of [`socket.socket.getsockname()`](socket.html#socket.socket.getsockname "socket.socket.getsockname")
    * SSL socket:

      + `'compression'`: the compression algorithm being used as a
        string, or `None` if the connection isnât compressed; result
        of [`ssl.SSLSocket.compression()`](ssl.html#ssl.SSLSocket.compression "ssl.SSLSocket.compression")
      + `'cipher'`: a three-value tuple containing the name of the
        cipher being used, the version of the SSL protocol that defines
        its use, and the number of secret bits being used; result of
        [`ssl.SSLSocket.cipher()`](ssl.html#ssl.SSLSocket.cipher "ssl.SSLSocket.cipher")
      + `'peercert'`: peer certificate; result of
        [`ssl.SSLSocket.getpeercert()`](ssl.html#ssl.SSLSocket.getpeercert "ssl.SSLSocket.getpeercert")
      + `'sslcontext'`: [`ssl.SSLContext`](ssl.html#ssl.SSLContext "ssl.SSLContext") instance
      + `'ssl_object'`: [`ssl.SSLObject`](ssl.html#ssl.SSLObject "ssl.SSLObject") or
        [`ssl.SSLSocket`](ssl.html#ssl.SSLSocket "ssl.SSLSocket") instance
    * pipe:

      + `'pipe'`: pipe object
    * subprocess:

      + `'subprocess'`: [`subprocess.Popen`](subprocess.html#subprocess.Popen "subprocess.Popen") instance

BaseTransport.set\_protocol(*protocol*)[Â¶](#asyncio.BaseTransport.set_protocol "Link to this definition")
:   Set a new protocol.

    Switching protocol should only be done when both
    protocols are documented to support the switch.

BaseTransport.get\_protocol()[Â¶](#asyncio.BaseTransport.get_protocol "Link to this definition")
:   Return the current protocol.

### Read-only Transports[Â¶](#read-only-transports "Link to this heading")

ReadTransport.is\_reading()[Â¶](#asyncio.ReadTransport.is_reading "Link to this definition")
:   Return `True` if the transport is receiving new data.

    Added in version 3.7.

ReadTransport.pause\_reading()[Â¶](#asyncio.ReadTransport.pause_reading "Link to this definition")
:   Pause the receiving end of the transport. No data will be passed to
    the protocolâs [`protocol.data_received()`](#asyncio.Protocol.data_received "asyncio.Protocol.data_received")
    method until [`resume_reading()`](#asyncio.ReadTransport.resume_reading "asyncio.ReadTransport.resume_reading") is called.

    Changed in version 3.7: The method is idempotent, i.e. it can be called when the
    transport is already paused or closed.

ReadTransport.resume\_reading()[Â¶](#asyncio.ReadTransport.resume_reading "Link to this definition")
:   Resume the receiving end. The protocolâs
    [`protocol.data_received()`](#asyncio.Protocol.data_received "asyncio.Protocol.data_received") method
    will be called once again if some data is available for reading.

    Changed in version 3.7: The method is idempotent, i.e. it can be called when the
    transport is already reading.

### Write-only Transports[Â¶](#write-only-transports "Link to this heading")

WriteTransport.abort()[Â¶](#asyncio.WriteTransport.abort "Link to this definition")
:   Close the transport immediately, without waiting for pending operations
    to complete. Buffered data will be lost. No more data will be received.
    The protocolâs [`protocol.connection_lost()`](#asyncio.BaseProtocol.connection_lost "asyncio.BaseProtocol.connection_lost") method will eventually be
    called with [`None`](constants.html#None "None") as its argument.

WriteTransport.can\_write\_eof()[Â¶](#asyncio.WriteTransport.can_write_eof "Link to this definition")
:   Return [`True`](constants.html#True "True") if the transport supports
    [`write_eof()`](#asyncio.WriteTransport.write_eof "asyncio.WriteTransport.write_eof"), [`False`](constants.html#False "False") if not.

WriteTransport.get\_write\_buffer\_size()[Â¶](#asyncio.WriteTransport.get_write_buffer_size "Link to this definition")
:   Return the current size of the output buffer used by the transport.

WriteTransport.get\_write\_buffer\_limits()[Â¶](#asyncio.WriteTransport.get_write_buffer_limits "Link to this definition")
:   Get the *high* and *low* watermarks for write flow control. Return a
    tuple `(low, high)` where *low* and *high* are positive number of
    bytes.

    Use [`set_write_buffer_limits()`](#asyncio.WriteTransport.set_write_buffer_limits "asyncio.WriteTransport.set_write_buffer_limits") to set the limits.

    Added in version 3.4.2.

WriteTransport.set\_write\_buffer\_limits(*high=None*, *low=None*)[Â¶](#asyncio.WriteTransport.set_write_buffer_limits "Link to this definition")
:   Set the *high* and *low* watermarks for write flow control.

    These two values (measured in number of
    bytes) control when the protocolâs
    [`protocol.pause_writing()`](#asyncio.BaseProtocol.pause_writing "asyncio.BaseProtocol.pause_writing")
    and [`protocol.resume_writing()`](#asyncio.BaseProtocol.resume_writing "asyncio.BaseProtocol.resume_writing")
    methods are called. If specified, the low watermark must be less
    than or equal to the high watermark. Neither *high* nor *low*
    can be negative.

    [`pause_writing()`](#asyncio.BaseProtocol.pause_writing "asyncio.BaseProtocol.pause_writing") is called when the buffer size
    becomes greater than or equal to the *high* value. If writing has
    been paused, [`resume_writing()`](#asyncio.BaseProtocol.resume_writing "asyncio.BaseProtocol.resume_writing") is called when
    the buffer size becomes less than or equal to the *low* value.

    The defaults are implementation-specific. If only the
    high watermark is given, the low watermark defaults to an
    implementation-specific value less than or equal to the
    high watermark. Setting *high* to zero forces *low* to zero as
    well, and causes [`pause_writing()`](#asyncio.BaseProtocol.pause_writing "asyncio.BaseProtocol.pause_writing") to be called
    whenever the buffer becomes non-empty. Setting *low* to zero causes
    [`resume_writing()`](#asyncio.BaseProtocol.resume_writing "asyncio.BaseProtocol.resume_writing") to be called only once the
    buffer is empty. Use of zero for either limit is generally
    sub-optimal as it reduces opportunities for doing I/O and
    computation concurrently.

    Use [`get_write_buffer_limits()`](#asyncio.WriteTransport.get_write_buffer_limits "asyncio.WriteTransport.get_write_buffer_limits")
    to get the limits.

WriteTransport.write(*data*)[Â¶](#asyncio.WriteTransport.write "Link to this definition")
:   Write some *data* bytes to the transport.

    This method does not block; it buffers the data and arranges for it
    to be sent out asynchronously.

WriteTransport.writelines(*list\_of\_data*)[Â¶](#asyncio.WriteTransport.writelines "Link to this definition")
:   Write a list (or any iterable) of data bytes to the transport.
    This is functionally equivalent to calling [`write()`](#asyncio.WriteTransport.write "asyncio.WriteTransport.write") on each
    element yielded by the iterable, but may be implemented more
    efficiently.

WriteTransport.write\_eof()[Â¶](#asyncio.WriteTransport.write_eof "Link to this definition")
:   Close the write end of the transport after flushing all buffered data.
    Data may still be received.

    This method can raise [`NotImplementedError`](exceptions.html#NotImplementedError "NotImplementedError") if the transport
    (e.g. SSL) doesnât support half-closed connections.

### Datagram Transports[Â¶](#datagram-transports "Link to this heading")

DatagramTransport.sendto(*data*, *addr=None*)[Â¶](#asyncio.DatagramTransport.sendto "Link to this definition")
:   Send the *data* bytes to the remote peer given by *addr* (a
    transport-dependent target address). If *addr* is [`None`](constants.html#None "None"),
    the data is sent to the target address given on transport
    creation.

    This method does not block; it buffers the data and arranges
    for it to be sent out asynchronously.

    Changed in version 3.13: This method can be called with an empty bytes object to send a
    zero-length datagram. The buffer size calculation used for flow
    control is also updated to account for the datagram header.

DatagramTransport.abort()[Â¶](#asyncio.DatagramTransport.abort "Link to this definition")
:   Close the transport immediately, without waiting for pending
    operations to complete. Buffered data will be lost.
    No more data will be received. The protocolâs
    [`protocol.connection_lost()`](#asyncio.BaseProtocol.connection_lost "asyncio.BaseProtocol.connection_lost")
    method will eventually be called with [`None`](constants.html#None "None") as its argument.

### Subprocess Transports[Â¶](#subprocess-transports "Link to this heading")

SubprocessTransport.get\_pid()[Â¶](#asyncio.SubprocessTransport.get_pid "Link to this definition")
:   Return the subprocess process id as an integer.

SubprocessTransport.get\_pipe\_transport(*fd*)[Â¶](#asyncio.SubprocessTransport.get_pipe_transport "Link to this definition")
:   Return the transport for the communication pipe corresponding to the
    integer file descriptor *fd*:

    * `0`: writable streaming transport of the standard input (*stdin*),
      or [`None`](constants.html#None "None") if the subprocess was not created with `stdin=PIPE`
    * `1`: readable streaming transport of the standard output (*stdout*),
      or [`None`](constants.html#None "None") if the subprocess was not created with `stdout=PIPE`
    * `2`: readable streaming transport of the standard error (*stderr*),
      or [`None`](constants.html#None "None") if the subprocess was not created with `stderr=PIPE`
    * other *fd*: [`None`](constants.html#None "None")

SubprocessTransport.get\_returncode()[Â¶](#asyncio.SubprocessTransport.get_returncode "Link to this definition")
:   Return the subprocess return code as an integer or [`None`](constants.html#None "None")
    if it hasnât returned, which is similar to the
    [`subprocess.Popen.returncode`](subprocess.html#subprocess.Popen.returncode "subprocess.Popen.returncode") attribute.

SubprocessTransport.kill()[Â¶](#asyncio.SubprocessTransport.kill "Link to this definition")
:   Kill the subprocess.

    On POSIX systems, the function sends SIGKILL to the subprocess.
    On Windows, this method is an alias for [`terminate()`](#asyncio.SubprocessTransport.terminate "asyncio.SubprocessTransport.terminate").

    See also [`subprocess.Popen.kill()`](subprocess.html#subprocess.Popen.kill "subprocess.Popen.kill").

SubprocessTransport.send\_signal(*signal*)[Â¶](#asyncio.SubprocessTransport.send_signal "Link to this definition")
:   Send the *signal* number to the subprocess, as in
    [`subprocess.Popen.send_signal()`](subprocess.html#subprocess.Popen.send_signal "subprocess.Popen.send_signal").

SubprocessTransport.terminate()[Â¶](#asyncio.SubprocessTransport.terminate "Link to this definition")
:   Stop the subprocess.

    On POSIX systems, this method sends [`SIGTERM`](signal.html#signal.SIGTERM "signal.SIGTERM") to the subprocess.
    On Windows, the Windows API function `TerminateProcess()` is called to
    stop the subprocess.

    See also [`subprocess.Popen.terminate()`](subprocess.html#subprocess.Popen.terminate "subprocess.Popen.terminate").

SubprocessTransport.close()[Â¶](#asyncio.SubprocessTransport.close "Link to this definition")
:   Kill the subprocess by calling the [`kill()`](#asyncio.SubprocessTransport.kill "asyncio.SubprocessTransport.kill") method.

    If the subprocess hasnât returned yet, and close transports of
    *stdin*, *stdout*, and *stderr* pipes.

## Protocols[Â¶](#protocols "Link to this heading")

**Source code:** [Lib/asyncio/protocols.py](https://github.com/python/cpython/tree/3.14/Lib/asyncio/protocols.py)

---

asyncio provides a set of abstract base classes that should be used
to implement network protocols. Those classes are meant to be used
together with [transports](#asyncio-transport).

Subclasses of abstract base protocol classes may implement some or
all methods. All these methods are callbacks: they are called by
transports on certain events, for example when some data is received.
A base protocol method should be called by the corresponding transport.

### Base Protocols[Â¶](#base-protocols "Link to this heading")

*class* asyncio.BaseProtocol[Â¶](#asyncio.BaseProtocol "Link to this definition")
:   Base protocol with methods that all protocols share.

*class* asyncio.Protocol(*BaseProtocol*)[Â¶](#asyncio.Protocol "Link to this definition")
:   The base class for implementing streaming protocols
    (TCP, Unix sockets, etc).

*class* asyncio.BufferedProtocol(*BaseProtocol*)[Â¶](#asyncio.BufferedProtocol "Link to this definition")
:   A base class for implementing streaming protocols with manual
    control of the receive buffer.

*class* asyncio.DatagramProtocol(*BaseProtocol*)[Â¶](#asyncio.DatagramProtocol "Link to this definition")
:   The base class for implementing datagram (UDP) protocols.

*class* asyncio.SubprocessProtocol(*BaseProtocol*)[Â¶](#asyncio.SubprocessProtocol "Link to this definition")
:   The base class for implementing protocols communicating with child
    processes (unidirectional pipes).

### Base Protocol[Â¶](#base-protocol "Link to this heading")

All asyncio protocols can implement Base Protocol callbacks.

Connection Callbacks

Connection callbacks are called on all protocols, exactly once per
a successful connection. All other protocol callbacks can only be
called between those two methods.

BaseProtocol.connection\_made(*transport*)[Â¶](#asyncio.BaseProtocol.connection_made "Link to this definition")
:   Called when a connection is made.

    The *transport* argument is the transport representing the
    connection. The protocol is responsible for storing the reference
    to its transport.

BaseProtocol.connection\_lost(*exc*)[Â¶](#asyncio.BaseProtocol.connection_lost "Link to this definition")
:   Called when the connection is lost or closed.

    The argument is either an exception object or [`None`](constants.html#None "None").
    The latter means a regular EOF is received, or the connection was
    aborted or closed by this side of the connection.

Flow Control Callbacks

Flow control callbacks can be called by transports to pause or
resume writing performed by the protocol.

See the documentation of the [`set_write_buffer_limits()`](#asyncio.WriteTransport.set_write_buffer_limits "asyncio.WriteTransport.set_write_buffer_limits")
method for more details.

BaseProtocol.pause\_writing()[Â¶](#asyncio.BaseProtocol.pause_writing "Link to this definition")
:   Called when the transportâs buffer goes over the high watermark.

BaseProtocol.resume\_writing()[Â¶](#asyncio.BaseProtocol.resume_writing "Link to this definition")
:   Called when the transportâs buffer drains below the low watermark.

If the buffer size equals the high watermark,
[`pause_writing()`](#asyncio.BaseProtocol.pause_writing "asyncio.BaseProtocol.pause_writing") is not called: the buffer size must
go strictly over.

Conversely, [`resume_writing()`](#asyncio.BaseProtocol.resume_writing "asyncio.BaseProtocol.resume_writing") is called when the
buffer size is equal or lower than the low watermark. These end
conditions are important to ensure that things go as expected when
either mark is zero.

### Streaming Protocols[Â¶](#streaming-protocols "Link to this heading")

Event methods, such as [`loop.create_server()`](asyncio-eventloop.html#asyncio.loop.create_server "asyncio.loop.create_server"),
[`loop.create_unix_server()`](asyncio-eventloop.html#asyncio.loop.create_unix_server "asyncio.loop.create_unix_server"), [`loop.create_connection()`](asyncio-eventloop.html#asyncio.loop.create_connection "asyncio.loop.create_connection"),
[`loop.create_unix_connection()`](asyncio-eventloop.html#asyncio.loop.create_unix_connection "asyncio.loop.create_unix_connection"), [`loop.connect_accepted_socket()`](asyncio-eventloop.html#asyncio.loop.connect_accepted_socket "asyncio.loop.connect_accepted_socket"),
[`loop.connect_read_pipe()`](asyncio-eventloop.html#asyncio.loop.connect_read_pipe "asyncio.loop.connect_read_pipe"), and [`loop.connect_write_pipe()`](asyncio-eventloop.html#asyncio.loop.connect_write_pipe "asyncio.loop.connect_write_pipe")
accept factories that return streaming protocols.

Protocol.data\_received(*data*)[Â¶](#asyncio.Protocol.data_received "Link to this definition")
:   Called when some data is received. *data* is a non-empty bytes
    object containing the incoming data.

    Whether the data is buffered, chunked or reassembled depends on
    the transport. In general, you shouldnât rely on specific semantics
    and instead make your parsing generic and flexible. However,
    data is always received in the correct order.

    The method can be called an arbitrary number of times while
    a connection is open.

    However, [`protocol.eof_received()`](#asyncio.Protocol.eof_received "asyncio.Protocol.eof_received")
    is called at most once. Once `eof_received()` is called,
    `data_received()` is not called anymore.

Protocol.eof\_received()[Â¶](#asyncio.Protocol.eof_received "Link to this definition")
:   Called when the other end signals it wonât send any more data
    (for example by calling [`transport.write_eof()`](#asyncio.WriteTransport.write_eof "asyncio.WriteTransport.write_eof"), if the other end also uses
    asyncio).

    This method may return a false value (including `None`), in which case
    the transport will close itself. Conversely, if this method returns a
    true value, the protocol used determines whether to close the transport.
    Since the default implementation returns `None`, it implicitly closes the
    connection.

    Some transports, including SSL, donât support half-closed connections,
    in which case returning true from this method will result in the connection
    being closed.

State machine:

```
start -> connection_made
    [-> data_received]*
    [-> eof_received]?
-> connection_lost -> end
```

### Buffered Streaming Protocols[Â¶](#buffered-streaming-protocols "Link to this heading")

Added in version 3.7.

Buffered Protocols can be used with any event loop method
that supports [Streaming Protocols](#streaming-protocols).

`BufferedProtocol` implementations allow explicit manual allocation
and control of the receive buffer. Event loops can then use the buffer
provided by the protocol to avoid unnecessary data copies. This
can result in noticeable performance improvement for protocols that
receive big amounts of data. Sophisticated protocol implementations
can significantly reduce the number of buffer allocations.

The following callbacks are called on [`BufferedProtocol`](#asyncio.BufferedProtocol "asyncio.BufferedProtocol")
instances:

BufferedProtocol.get\_buffer(*sizehint*)[Â¶](#asyncio.BufferedProtocol.get_buffer "Link to this definition")
:   Called to allocate a new receive buffer.

    *sizehint* is the recommended minimum size for the returned
    buffer. It is acceptable to return smaller or larger buffers
    than what *sizehint* suggests. When set to -1, the buffer size
    can be arbitrary. It is an error to return a buffer with a zero size.

    `get_buffer()` must return an object implementing the
    [buffer protocol](../c-api/buffer.html#bufferobjects).

BufferedProtocol.buffer\_updated(*nbytes*)[Â¶](#asyncio.BufferedProtocol.buffer_updated "Link to this definition")
:   Called when the buffer was updated with the received data.

    *nbytes* is the total number of bytes that were written to the buffer.

BufferedProtocol.eof\_received()[Â¶](#asyncio.BufferedProtocol.eof_received "Link to this definition")
:   See the documentation of the [`protocol.eof_received()`](#asyncio.Protocol.eof_received "asyncio.Protocol.eof_received") method.

[`get_buffer()`](#asyncio.BufferedProtocol.get_buffer "asyncio.BufferedProtocol.get_buffer") can be called an arbitrary number
of times during a connection. However, [`protocol.eof_received()`](#asyncio.Protocol.eof_received "asyncio.Protocol.eof_received") is called at most once
and, if called, `get_buffer()` and
[`buffer_updated()`](#asyncio.BufferedProtocol.buffer_updated "asyncio.BufferedProtocol.buffer_updated") wonât be called after it.

State machine:

```
start -> connection_made
    [-> get_buffer
        [-> buffer_updated]?
    ]*
    [-> eof_received]?
-> connection_lost -> end
```

### Datagram Protocols[Â¶](#datagram-protocols "Link to this heading")

Datagram Protocol instances should be constructed by protocol
factories passed to the [`loop.create_datagram_endpoint()`](asyncio-eventloop.html#asyncio.loop.create_datagram_endpoint "asyncio.loop.create_datagram_endpoint") method.

DatagramProtocol.datagram\_received(*data*, *addr*)[Â¶](#asyncio.DatagramProtocol.datagram_received "Link to this definition")
:   Called when a datagram is received. *data* is a bytes object containing
    the incoming data. *addr* is the address of the peer sending the data;
    the exact format depends on the transport.

DatagramProtocol.error\_received(*exc*)[Â¶](#asyncio.DatagramProtocol.error_received "Link to this definition")
:   Called when a previous send or receive operation raises an
    [`OSError`](exceptions.html#OSError "OSError"). *exc* is the `OSError` instance.

    This method is called in rare conditions, when the transport (e.g. UDP)
    detects that a datagram could not be delivered to its recipient.
    In many conditions though, undeliverable datagrams will be silently
    dropped.

Note

On BSD systems (macOS, FreeBSD, etc.) flow control is not supported
for datagram protocols, because there is no reliable way to detect send
failures caused by writing too many packets.

The socket always appears âreadyâ and excess packets are dropped. An
[`OSError`](exceptions.html#OSError "OSError") with `errno` set to [`errno.ENOBUFS`](errno.html#errno.ENOBUFS "errno.ENOBUFS") may
or may not be raised; if it is raised, it will be reported to
[`DatagramProtocol.error_received()`](#asyncio.DatagramProtocol.error_received "asyncio.DatagramProtocol.error_received") but otherwise ignored.

### Subprocess Protocols[Â¶](#subprocess-protocols "Link to this heading")

Subprocess Protocol instances should be constructed by protocol
factories passed to the [`loop.subprocess_exec()`](asyncio-eventloop.html#asyncio.loop.subprocess_exec "asyncio.loop.subprocess_exec") and
[`loop.subprocess_shell()`](asyncio-eventloop.html#asyncio.loop.subprocess_shell "asyncio.loop.subprocess_shell") methods.

SubprocessProtocol.pipe\_data\_received(*fd*, *data*)[Â¶](#asyncio.SubprocessProtocol.pipe_data_received "Link to this definition")
:   Called when the child process writes data into its stdout or stderr
    pipe.

    *fd* is the integer file descriptor of the pipe.

    *data* is a non-empty bytes object containing the received data.

SubprocessProtocol.pipe\_connection\_lost(*fd*, *exc*)[Â¶](#asyncio.SubprocessProtocol.pipe_connection_lost "Link to this definition")
:   Called when one of the pipes communicating with the child process
    is closed.

    *fd* is the integer file descriptor that was closed.

SubprocessProtocol.process\_exited()[Â¶](#asyncio.SubprocessProtocol.process_exited "Link to this definition")
:   Called when the child process has exited.

    It can be called before [`pipe_data_received()`](#asyncio.SubprocessProtocol.pipe_data_received "asyncio.SubprocessProtocol.pipe_data_received") and
    [`pipe_connection_lost()`](#asyncio.SubprocessProtocol.pipe_connection_lost "asyncio.SubprocessProtocol.pipe_connection_lost") methods.

## Examples[Â¶](#examples "Link to this heading")

### TCP Echo Server[Â¶](#tcp-echo-server "Link to this heading")

Create a TCP echo server using the [`loop.create_server()`](asyncio-eventloop.html#asyncio.loop.create_server "asyncio.loop.create_server") method, send back
received data, and close the connection:

```
import asyncio


class EchoServerProtocol(asyncio.Protocol):
    def connection_made(self, transport):
        peername = transport.get_extra_info('peername')
        print('Connection from {}'.format(peername))
        self.transport = transport

    def data_received(self, data):
        message = data.decode()
        print('Data received: {!r}'.format(message))

        print('Send: {!r}'.format(message))
        self.transport.write(data)

        print('Close the client socket')
        self.transport.close()


async def main():
    # Get a reference to the event loop as we plan to use
    # low-level APIs.
    loop = asyncio.get_running_loop()

    server = await loop.create_server(
        EchoServerProtocol,
        '127.0.0.1', 8888)

    async with server:
        await server.serve_forever()


asyncio.run(main())
```

See also

The [TCP echo server using streams](asyncio-stream.html#asyncio-tcp-echo-server-streams)
example uses the high-level [`asyncio.start_server()`](asyncio-stream.html#asyncio.start_server "asyncio.start_server") function.

### TCP Echo Client[Â¶](#tcp-echo-client "Link to this heading")

A TCP echo client using the [`loop.create_connection()`](asyncio-eventloop.html#asyncio.loop.create_connection "asyncio.loop.create_connection") method, sends
data, and waits until the connection is closed:

```
import asyncio


class EchoClientProtocol(asyncio.Protocol):
    def __init__(self, message, on_con_lost):
        self.message = message
        self.on_con_lost = on_con_lost

    def connection_made(self, transport):
        transport.write(self.message.encode())
        print('Data sent: {!r}'.format(self.message))

    def data_received(self, data):
        print('Data received: {!r}'.format(data.decode()))

    def connection_lost(self, exc):
        print('The server closed the connection')
        self.on_con_lost.set_result(True)


async def main():
    # Get a reference to the event loop as we plan to use
    # low-level APIs.
    loop = asyncio.get_running_loop()

    on_con_lost = loop.create_future()
    message = 'Hello World!'

    transport, protocol = await loop.create_connection(
        lambda: EchoClientProtocol(message, on_con_lost),
        '127.0.0.1', 8888)

    # Wait until the protocol signals that the connection
    # is lost and close the transport.
    try:
        await on_con_lost
    finally:
        transport.close()


asyncio.run(main())
```

See also

The [TCP echo client using streams](asyncio-stream.html#asyncio-tcp-echo-client-streams)
example uses the high-level [`asyncio.open_connection()`](asyncio-stream.html#asyncio.open_connection "asyncio.open_connection") function.

### UDP Echo Server[Â¶](#udp-echo-server "Link to this heading")

A UDP echo server, using the [`loop.create_datagram_endpoint()`](asyncio-eventloop.html#asyncio.loop.create_datagram_endpoint "asyncio.loop.create_datagram_endpoint")
method, sends back received data:

```
import asyncio


class EchoServerProtocol:
    def connection_made(self, transport):
        self.transport = transport

    def datagram_received(self, data, addr):
        message = data.decode()
        print('Received %r from %s' % (message, addr))
        print('Send %r to %s' % (message, addr))
        self.transport.sendto(data, addr)


async def main():
    print("Starting UDP server")

    # Get a reference to the event loop as we plan to use
    # low-level APIs.
    loop = asyncio.get_running_loop()

    # One protocol instance will be created to serve all
    # client requests.
    transport, protocol = await loop.create_datagram_endpoint(
        EchoServerProtocol,
        local_addr=('127.0.0.1', 9999))

    try:
        await asyncio.sleep(3600)  # Serve for 1 hour.
    finally:
        transport.close()


asyncio.run(main())
```

### UDP Echo Client[Â¶](#udp-echo-client "Link to this heading")

A UDP echo client, using the [`loop.create_datagram_endpoint()`](asyncio-eventloop.html#asyncio.loop.create_datagram_endpoint "asyncio.loop.create_datagram_endpoint")
method, sends data and closes the transport when it receives the answer:

```
import asyncio


class EchoClientProtocol:
    def __init__(self, message, on_con_lost):
        self.message = message
        self.on_con_lost = on_con_lost
        self.transport = None

    def connection_made(self, transport):
        self.transport = transport
        print('Send:', self.message)
        self.transport.sendto(self.message.encode())

    def datagram_received(self, data, addr):
        print("Received:", data.decode())

        print("Close the socket")
        self.transport.close()

    def error_received(self, exc):
        print('Error received:', exc)

    def connection_lost(self, exc):
        print("Connection closed")
        self.on_con_lost.set_result(True)


async def main():
    # Get a reference to the event loop as we plan to use
    # low-level APIs.
    loop = asyncio.get_running_loop()

    on_con_lost = loop.create_future()
    message = "Hello World!"

    transport, protocol = await loop.create_datagram_endpoint(
        lambda: EchoClientProtocol(message, on_con_lost),
        remote_addr=('127.0.0.1', 9999))

    try:
        await on_con_lost
    finally:
        transport.close()


asyncio.run(main())
```

### Connecting Existing Sockets[Â¶](#connecting-existing-sockets "Link to this heading")

Wait until a socket receives data using the
[`loop.create_connection()`](asyncio-eventloop.html#asyncio.loop.create_connection "asyncio.loop.create_connection") method with a protocol:

```
import asyncio
import socket


class MyProtocol(asyncio.Protocol):

    def __init__(self, on_con_lost):
        self.transport = None
        self.on_con_lost = on_con_lost

    def connection_made(self, transport):
        self.transport = transport

    def data_received(self, data):
        print("Received:", data.decode())

        # We are done: close the transport;
        # connection_lost() will be called automatically.
        self.transport.close()

    def connection_lost(self, exc):
        # The socket has been closed
        self.on_con_lost.set_result(True)


async def main():
    # Get a reference to the event loop as we plan to use
    # low-level APIs.
    loop = asyncio.get_running_loop()
    on_con_lost = loop.create_future()

    # Create a pair of connected sockets
    rsock, wsock = socket.socketpair()

    # Register the socket to wait for data.
    transport, protocol = await loop.create_connection(
        lambda: MyProtocol(on_con_lost), sock=rsock)

    # Simulate the reception of data from the network.
    loop.call_soon(wsock.send, 'abc'.encode())

    try:
        await protocol.on_con_lost
    finally:
        transport.close()
        wsock.close()

asyncio.run(main())
```

See also

The [watch a file descriptor for read events](asyncio-eventloop.html#asyncio-example-watch-fd) example uses the low-level
[`loop.add_reader()`](asyncio-eventloop.html#asyncio.loop.add_reader "asyncio.loop.add_reader") method to register an FD.

The [register an open socket to wait for data using streams](asyncio-stream.html#asyncio-example-create-connection-streams) example uses high-level streams
created by the [`open_connection()`](asyncio-stream.html#asyncio.open_connection "asyncio.open_connection") function in a coroutine.

### loop.subprocess\_exec() and SubprocessProtocol[Â¶](#loop-subprocess-exec-and-subprocessprotocol "Link to this heading")

An example of a subprocess protocol used to get the output of a
subprocess and to wait for the subprocess exit.

The subprocess is created by the [`loop.subprocess_exec()`](asyncio-eventloop.html#asyncio.loop.subprocess_exec "asyncio.loop.subprocess_exec") method:

```
import asyncio
import sys

class DateProtocol(asyncio.SubprocessProtocol):
    def __init__(self, exit_future):
        self.exit_future = exit_future
        self.output = bytearray()
        self.pipe_closed = False
        self.exited = False

    def pipe_connection_lost(self, fd, exc):
        self.pipe_closed = True
        self.check_for_exit()

    def pipe_data_received(self, fd, data):
        self.output.extend(data)

    def process_exited(self):
        self.exited = True
        # process_exited() method can be called before
        # pipe_connection_lost() method: wait until both methods are
        # called.
        self.check_for_exit()

    def check_for_exit(self):
        if self.pipe_closed and self.exited:
            self.exit_future.set_result(True)

async def get_date():
    # Get a reference to the event loop as we plan to use
    # low-level APIs.
    loop = asyncio.get_running_loop()

    code = 'import datetime as dt; print(dt.datetime.now())'
    exit_future = asyncio.Future(loop=loop)

    # Create the subprocess controlled by DateProtocol;
    # redirect the standard output into a pipe.
    transport, protocol = await loop.subprocess_exec(
        lambda: DateProtocol(exit_future),
        sys.executable, '-c', code,
        stdin=None, stderr=None)

    # Wait for the subprocess exit using the process_exited()
    # method of the protocol.
    await exit_future

    # Close the stdout pipe.
    transport.close()

    # Read the output which was collected by the
    # pipe_data_received() method of the protocol.
    data = bytes(protocol.output)
    return data.decode('ascii').rstrip()

date = asyncio.run(get_date())
print(f"Current date: {date}")
```

See also the [same example](asyncio-subprocess.html#asyncio-example-create-subprocess-exec)
written using high-level APIs.
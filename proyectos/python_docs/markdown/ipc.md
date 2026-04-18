# Networking and Interprocess Communication[Â¶](#networking-and-interprocess-communication "Link to this heading")

The modules described in this chapter provide mechanisms for
networking and inter-processes communication.

Some modules only work for two processes that are on the same machine, e.g.
[`signal`](signal.html#module-signal "signal: Set handlers for asynchronous events.") and [`mmap`](mmap.html#module-mmap "mmap: Interface to memory-mapped files for Unix and Windows."). Other modules support networking protocols
that two or more processes can use to communicate across machines.

The list of modules described in this chapter is:

* [`asyncio` â Asynchronous I/O](asyncio.html)
* [`socket` â Low-level networking interface](socket.html)
* [`ssl` â TLS/SSL wrapper for socket objects](ssl.html)
* [`select` â Waiting for I/O completion](select.html)
* [`selectors` â High-level I/O multiplexing](selectors.html)
* [`signal` â Set handlers for asynchronous events](signal.html)
* [`mmap` â Memory-mapped file support](mmap.html)
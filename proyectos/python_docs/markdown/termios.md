# `termios` â POSIX style tty control[Â¶](#module-termios "Link to this heading")

---

This module provides an interface to the POSIX calls for tty I/O control. For a
complete description of these calls, see *[termios(3)](https://manpages.debian.org/termios(3))* Unix manual
page. It is only available for those Unix versions that support POSIX
*termios* style tty I/O control configured during installation.

[Availability](intro.html#availability): Unix.

All functions in this module take a file descriptor *fd* as their first
argument. This can be an integer file descriptor, such as returned by
`sys.stdin.fileno()`, or a [file object](../glossary.html#term-file-object), such as `sys.stdin` itself.

This module also defines all the constants needed to work with the functions
provided here; these have the same name as their counterparts in C. Please
refer to your system documentation for more information on using these terminal
control interfaces.

The module defines the following functions:

termios.tcgetattr(*fd*)[Â¶](#termios.tcgetattr "Link to this definition")
:   Return a list containing the tty attributes for file descriptor *fd*, as
    follows: `[iflag, oflag, cflag, lflag, ispeed, ospeed, cc]` where *cc* is a
    list of the tty special characters (each a string of length 1, except the
    items with indices `VMIN` and `VTIME`, which are integers when
    these fields are defined). The interpretation of the flags and the speeds as
    well as the indexing in the *cc* array must be done using the symbolic
    constants defined in the `termios` module.

termios.tcsetattr(*fd*, *when*, *attributes*)[Â¶](#termios.tcsetattr "Link to this definition")
:   Set the tty attributes for file descriptor *fd* from the *attributes*, which is
    a list like the one returned by [`tcgetattr()`](#termios.tcgetattr "termios.tcgetattr"). The *when* argument
    determines when the attributes are changed:

    termios.TCSANOW[Â¶](#termios.TCSANOW "Link to this definition")
    :   Change attributes immediately.

    termios.TCSADRAIN[Â¶](#termios.TCSADRAIN "Link to this definition")
    :   Change attributes after transmitting all queued output.

    termios.TCSAFLUSH[Â¶](#termios.TCSAFLUSH "Link to this definition")
    :   Change attributes after transmitting all queued output and
        discarding all queued input.

termios.tcsendbreak(*fd*, *duration*)[Â¶](#termios.tcsendbreak "Link to this definition")
:   Send a break on file descriptor *fd*. A zero *duration* sends a break for
    0.25â0.5 seconds; a nonzero *duration* has a system dependent meaning.

termios.tcdrain(*fd*)[Â¶](#termios.tcdrain "Link to this definition")
:   Wait until all output written to file descriptor *fd* has been transmitted.

termios.tcflush(*fd*, *queue*)[Â¶](#termios.tcflush "Link to this definition")
:   Discard queued data on file descriptor *fd*. The *queue* selector specifies
    which queue: `TCIFLUSH` for the input queue, `TCOFLUSH` for the
    output queue, or `TCIOFLUSH` for both queues.

termios.tcflow(*fd*, *action*)[Â¶](#termios.tcflow "Link to this definition")
:   Suspend or resume input or output on file descriptor *fd*. The *action*
    argument can be `TCOOFF` to suspend output, `TCOON` to restart
    output, `TCIOFF` to suspend input, or `TCION` to restart input.

termios.tcgetwinsize(*fd*)[Â¶](#termios.tcgetwinsize "Link to this definition")
:   Return a tuple `(ws_row, ws_col)` containing the tty window size for file
    descriptor *fd*. Requires `termios.TIOCGWINSZ` or
    `termios.TIOCGSIZE`.

    Added in version 3.11.

termios.tcsetwinsize(*fd*, *winsize*)[Â¶](#termios.tcsetwinsize "Link to this definition")
:   Set the tty window size for file descriptor *fd* from *winsize*, which is
    a two-item tuple `(ws_row, ws_col)` like the one returned by
    [`tcgetwinsize()`](#termios.tcgetwinsize "termios.tcgetwinsize"). Requires at least one of the pairs
    (`termios.TIOCGWINSZ`, `termios.TIOCSWINSZ`);
    (`termios.TIOCGSIZE`, `termios.TIOCSSIZE`) to be defined.

    Added in version 3.11.

See also

Module [`tty`](tty.html#module-tty "tty: Utility functions that perform common terminal control operations.")
:   Convenience functions for common terminal control operations.

## Example[Â¶](#example "Link to this heading")

Hereâs a function that prompts for a password with echoing turned off. Note the
technique using a separate [`tcgetattr()`](#termios.tcgetattr "termios.tcgetattr") call and a [`try`](../reference/compound_stmts.html#try) â¦
[`finally`](../reference/compound_stmts.html#finally) statement to ensure that the old tty attributes are restored
exactly no matter what happens:

```
def getpass(prompt="Password: "):
    import termios, sys
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    new = termios.tcgetattr(fd)
    new[3] = new[3] & ~termios.ECHO          # lflags
    try:
        termios.tcsetattr(fd, termios.TCSADRAIN, new)
        passwd = input(prompt)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)
    return passwd
```
# `tty` â Terminal control functions[Â¶](#module-tty "Link to this heading")

**Source code:** [Lib/tty.py](https://github.com/python/cpython/tree/3.14/Lib/tty.py)

---

The `tty` module defines functions for putting the tty into cbreak and raw
modes.

[Availability](intro.html#availability): Unix.

Because it requires the [`termios`](termios.html#module-termios "termios: POSIX style tty control.") module, it will work only on Unix.

The `tty` module defines the following functions:

tty.cfmakeraw(*mode*)[Â¶](#tty.cfmakeraw "Link to this definition")
:   Convert the tty attribute list *mode*, which is a list like the one returned
    by [`termios.tcgetattr()`](termios.html#termios.tcgetattr "termios.tcgetattr"), to that of a tty in raw mode.

    Added in version 3.12.

tty.cfmakecbreak(*mode*)[Â¶](#tty.cfmakecbreak "Link to this definition")
:   Convert the tty attribute list *mode*, which is a list like the one returned
    by [`termios.tcgetattr()`](termios.html#termios.tcgetattr "termios.tcgetattr"), to that of a tty in cbreak mode.

    This clears the `ECHO` and `ICANON` local mode flags in *mode* as well
    as setting the minimum input to 1 byte with no delay.

    Added in version 3.12.

    Changed in version 3.12.2: The `ICRNL` flag is no longer cleared. This matches Linux and macOS
    `stty cbreak` behavior and what [`setcbreak()`](#tty.setcbreak "tty.setcbreak") historically did.

tty.setraw(*fd*, *when=termios.TCSAFLUSH*)[Â¶](#tty.setraw "Link to this definition")
:   Change the mode of the file descriptor *fd* to raw. If *when* is omitted, it
    defaults to [`termios.TCSAFLUSH`](termios.html#termios.TCSAFLUSH "termios.TCSAFLUSH"), and is passed to
    [`termios.tcsetattr()`](termios.html#termios.tcsetattr "termios.tcsetattr"). The return value of [`termios.tcgetattr()`](termios.html#termios.tcgetattr "termios.tcgetattr")
    is saved before setting *fd* to raw mode; this value is returned.

    Changed in version 3.12: The return value is now the original tty attributes, instead of `None`.

tty.setcbreak(*fd*, *when=termios.TCSAFLUSH*)[Â¶](#tty.setcbreak "Link to this definition")
:   Change the mode of file descriptor *fd* to cbreak. If *when* is omitted, it
    defaults to [`termios.TCSAFLUSH`](termios.html#termios.TCSAFLUSH "termios.TCSAFLUSH"), and is passed to
    [`termios.tcsetattr()`](termios.html#termios.tcsetattr "termios.tcsetattr"). The return value of [`termios.tcgetattr()`](termios.html#termios.tcgetattr "termios.tcgetattr")
    is saved before setting *fd* to cbreak mode; this value is returned.

    This clears the `ECHO` and `ICANON` local mode flags as well as setting
    the minimum input to 1 byte with no delay.

    Changed in version 3.12: The return value is now the original tty attributes, instead of `None`.

    Changed in version 3.12.2: The `ICRNL` flag is no longer cleared. This restores the behavior
    of Python 3.11 and earlier as well as matching what Linux, macOS, & BSDs
    describe in their `stty(1)` man pages regarding cbreak mode.

See also

Module [`termios`](termios.html#module-termios "termios: POSIX style tty control.")
:   Low-level terminal control interface.
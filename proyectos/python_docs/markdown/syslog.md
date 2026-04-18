# `syslog` â Unix syslog library routines[Â¶](#module-syslog "Link to this heading")

---

This module provides an interface to the Unix `syslog` library routines.
Refer to the Unix manual pages for a detailed description of the `syslog`
facility.

[Availability](intro.html#availability): Unix, not WASI, not iOS.

This module wraps the system `syslog` family of routines. A pure Python
library that can speak to a syslog server is available in the
[`logging.handlers`](logging.handlers.html#module-logging.handlers "logging.handlers: Handlers for the logging module.") module as [`SysLogHandler`](logging.handlers.html#logging.handlers.SysLogHandler "logging.handlers.SysLogHandler").

The module defines the following functions:

syslog.syslog(*message*)[Â¶](#syslog.syslog "Link to this definition")

syslog.syslog(*priority*, *message*)
:   Send the string *message* to the system logger. A trailing newline is added
    if necessary. Each message is tagged with a priority composed of a
    *facility* and a *level*. The optional *priority* argument, which defaults
    to [`LOG_INFO`](#syslog.LOG_INFO "syslog.LOG_INFO"), determines the message priority. If the facility is
    not encoded in *priority* using logical-or (`LOG_INFO | LOG_USER`), the
    value given in the [`openlog()`](#syslog.openlog "syslog.openlog") call is used.

    If [`openlog()`](#syslog.openlog "syslog.openlog") has not been called prior to the call to `syslog()`,
    `openlog()` will be called with no arguments.

    Raises an [auditing event](sys.html#auditing) `syslog.syslog` with arguments `priority`, `message`.

    Changed in version 3.2: In previous versions, [`openlog()`](#syslog.openlog "syslog.openlog") would not be called automatically if
    it wasnât called prior to the call to `syslog()`, deferring to the syslog
    implementation to call `openlog()`.

    Changed in version 3.12: This function is restricted in subinterpreters.
    (Only code that runs in multiple interpreters is affected and
    the restriction is not relevant for most users.)
    [`openlog()`](#syslog.openlog "syslog.openlog") must be called in the main interpreter before `syslog()` may be used
    in a subinterpreter. Otherwise it will raise [`RuntimeError`](exceptions.html#RuntimeError "RuntimeError").

syslog.openlog([*ident*[, *logoption*[, *facility*]]])[Â¶](#syslog.openlog "Link to this definition")
:   Logging options of subsequent [`syslog()`](#module-syslog "syslog: An interface to the Unix syslog library routines.") calls can be set by calling
    `openlog()`. `syslog()` will call `openlog()` with no arguments
    if the log is not currently open.

    The optional *ident* keyword argument is a string which is prepended to every
    message, and defaults to `sys.argv[0]` with leading path components
    stripped. The optional *logoption* keyword argument (default is 0) is a bit
    field â see below for possible values to combine. The optional *facility*
    keyword argument (default is [`LOG_USER`](#syslog.LOG_USER "syslog.LOG_USER")) sets the default facility for
    messages which do not have a facility explicitly encoded.

    Raises an [auditing event](sys.html#auditing) `syslog.openlog` with arguments `ident`, `logoption`, `facility`.

    Changed in version 3.2: In previous versions, keyword arguments were not allowed, and *ident* was
    required.

    Changed in version 3.12: This function is restricted in subinterpreters.
    (Only code that runs in multiple interpreters is affected and
    the restriction is not relevant for most users.)
    This may only be called in the main interpreter.
    It will raise [`RuntimeError`](exceptions.html#RuntimeError "RuntimeError") if called in a subinterpreter.

syslog.closelog()[Â¶](#syslog.closelog "Link to this definition")
:   Reset the syslog module values and call the system library `closelog()`.

    This causes the module to behave as it does when initially imported. For
    example, [`openlog()`](#syslog.openlog "syslog.openlog") will be called on the first [`syslog()`](#module-syslog "syslog: An interface to the Unix syslog library routines.") call (if
    `openlog()` hasnât already been called), and *ident* and other
    `openlog()` parameters are reset to defaults.

    Raises an [auditing event](sys.html#auditing) `syslog.closelog` with no arguments.

    Changed in version 3.12: This function is restricted in subinterpreters.
    (Only code that runs in multiple interpreters is affected and
    the restriction is not relevant for most users.)
    This may only be called in the main interpreter.
    It will raise [`RuntimeError`](exceptions.html#RuntimeError "RuntimeError") if called in a subinterpreter.

syslog.setlogmask(*maskpri*)[Â¶](#syslog.setlogmask "Link to this definition")
:   Set the priority mask to *maskpri* and return the previous mask value. Calls
    to [`syslog()`](#module-syslog "syslog: An interface to the Unix syslog library routines.") with a priority level not set in *maskpri* are ignored.
    The default is to log all priorities. The function `LOG_MASK(pri)`
    calculates the mask for the individual priority *pri*. The function
    `LOG_UPTO(pri)` calculates the mask for all priorities up to and including
    *pri*.

    Raises an [auditing event](sys.html#auditing) `syslog.setlogmask` with argument `maskpri`.

The module defines the following constants:

syslog.LOG\_EMERG[Â¶](#syslog.LOG_EMERG "Link to this definition")

syslog.LOG\_ALERT[Â¶](#syslog.LOG_ALERT "Link to this definition")

syslog.LOG\_CRIT[Â¶](#syslog.LOG_CRIT "Link to this definition")

syslog.LOG\_ERR[Â¶](#syslog.LOG_ERR "Link to this definition")

syslog.LOG\_WARNING[Â¶](#syslog.LOG_WARNING "Link to this definition")

syslog.LOG\_NOTICE[Â¶](#syslog.LOG_NOTICE "Link to this definition")

syslog.LOG\_INFO[Â¶](#syslog.LOG_INFO "Link to this definition")

syslog.LOG\_DEBUG[Â¶](#syslog.LOG_DEBUG "Link to this definition")
:   Priority levels (high to low).

syslog.LOG\_AUTH[Â¶](#syslog.LOG_AUTH "Link to this definition")

syslog.LOG\_AUTHPRIV[Â¶](#syslog.LOG_AUTHPRIV "Link to this definition")

syslog.LOG\_CRON[Â¶](#syslog.LOG_CRON "Link to this definition")

syslog.LOG\_DAEMON[Â¶](#syslog.LOG_DAEMON "Link to this definition")

syslog.LOG\_FTP[Â¶](#syslog.LOG_FTP "Link to this definition")

syslog.LOG\_INSTALL[Â¶](#syslog.LOG_INSTALL "Link to this definition")

syslog.LOG\_KERN[Â¶](#syslog.LOG_KERN "Link to this definition")

syslog.LOG\_LAUNCHD[Â¶](#syslog.LOG_LAUNCHD "Link to this definition")

syslog.LOG\_LPR[Â¶](#syslog.LOG_LPR "Link to this definition")

syslog.LOG\_MAIL[Â¶](#syslog.LOG_MAIL "Link to this definition")

syslog.LOG\_NETINFO[Â¶](#syslog.LOG_NETINFO "Link to this definition")

syslog.LOG\_NEWS[Â¶](#syslog.LOG_NEWS "Link to this definition")

syslog.LOG\_RAS[Â¶](#syslog.LOG_RAS "Link to this definition")

syslog.LOG\_REMOTEAUTH[Â¶](#syslog.LOG_REMOTEAUTH "Link to this definition")

syslog.LOG\_SYSLOG[Â¶](#syslog.LOG_SYSLOG "Link to this definition")

syslog.LOG\_USER[Â¶](#syslog.LOG_USER "Link to this definition")

syslog.LOG\_UUCP[Â¶](#syslog.LOG_UUCP "Link to this definition")

syslog.LOG\_LOCAL0[Â¶](#syslog.LOG_LOCAL0 "Link to this definition")

syslog.LOG\_LOCAL1[Â¶](#syslog.LOG_LOCAL1 "Link to this definition")

syslog.LOG\_LOCAL2[Â¶](#syslog.LOG_LOCAL2 "Link to this definition")

syslog.LOG\_LOCAL3[Â¶](#syslog.LOG_LOCAL3 "Link to this definition")

syslog.LOG\_LOCAL4[Â¶](#syslog.LOG_LOCAL4 "Link to this definition")

syslog.LOG\_LOCAL5[Â¶](#syslog.LOG_LOCAL5 "Link to this definition")

syslog.LOG\_LOCAL6[Â¶](#syslog.LOG_LOCAL6 "Link to this definition")

syslog.LOG\_LOCAL7[Â¶](#syslog.LOG_LOCAL7 "Link to this definition")
:   Facilities, depending on availability in `<syslog.h>` for [`LOG_AUTHPRIV`](#syslog.LOG_AUTHPRIV "syslog.LOG_AUTHPRIV"),
    [`LOG_FTP`](#syslog.LOG_FTP "syslog.LOG_FTP"), [`LOG_NETINFO`](#syslog.LOG_NETINFO "syslog.LOG_NETINFO"), [`LOG_REMOTEAUTH`](#syslog.LOG_REMOTEAUTH "syslog.LOG_REMOTEAUTH"),
    [`LOG_INSTALL`](#syslog.LOG_INSTALL "syslog.LOG_INSTALL") and [`LOG_RAS`](#syslog.LOG_RAS "syslog.LOG_RAS").

    Changed in version 3.13: Added [`LOG_FTP`](#syslog.LOG_FTP "syslog.LOG_FTP"), [`LOG_NETINFO`](#syslog.LOG_NETINFO "syslog.LOG_NETINFO"), [`LOG_REMOTEAUTH`](#syslog.LOG_REMOTEAUTH "syslog.LOG_REMOTEAUTH"),
    [`LOG_INSTALL`](#syslog.LOG_INSTALL "syslog.LOG_INSTALL"), [`LOG_RAS`](#syslog.LOG_RAS "syslog.LOG_RAS"), and [`LOG_LAUNCHD`](#syslog.LOG_LAUNCHD "syslog.LOG_LAUNCHD").

syslog.LOG\_PID[Â¶](#syslog.LOG_PID "Link to this definition")

syslog.LOG\_CONS[Â¶](#syslog.LOG_CONS "Link to this definition")

syslog.LOG\_NDELAY[Â¶](#syslog.LOG_NDELAY "Link to this definition")

syslog.LOG\_ODELAY[Â¶](#syslog.LOG_ODELAY "Link to this definition")

syslog.LOG\_NOWAIT[Â¶](#syslog.LOG_NOWAIT "Link to this definition")

syslog.LOG\_PERROR[Â¶](#syslog.LOG_PERROR "Link to this definition")
:   Log options, depending on availability in `<syslog.h>` for
    [`LOG_ODELAY`](#syslog.LOG_ODELAY "syslog.LOG_ODELAY"), [`LOG_NOWAIT`](#syslog.LOG_NOWAIT "syslog.LOG_NOWAIT") and [`LOG_PERROR`](#syslog.LOG_PERROR "syslog.LOG_PERROR").

## Examples[Â¶](#examples "Link to this heading")

### Simple example[Â¶](#simple-example "Link to this heading")

A simple set of examples:

```
import syslog

syslog.syslog('Processing started')
if error:
    syslog.syslog(syslog.LOG_ERR, 'Processing started')
```

An example of setting some log options, these would include the process ID in
logged messages, and write the messages to the destination facility used for
mail logging:

```
syslog.openlog(logoption=syslog.LOG_PID, facility=syslog.LOG_MAIL)
syslog.syslog('E-mail processing initiated...')
```
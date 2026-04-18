# `errno` â Standard errno system symbols[Â¶](#module-errno "Link to this heading")

---

This module makes available standard `errno` system symbols. The value of each
symbol is the corresponding integer value. The names and descriptions are
borrowed from `linux/include/errno.h`, which should be
all-inclusive.

errno.errorcode[Â¶](#errno.errorcode "Link to this definition")
:   Dictionary providing a mapping from the errno value to the string name in the
    underlying system. For instance, `errno.errorcode[errno.EPERM]` maps to
    `'EPERM'`.

To translate a numeric error code to an error message, use [`os.strerror()`](os.html#os.strerror "os.strerror").

Of the following list, symbols that are not used on the current platform are not
defined by the module. The specific list of defined symbols is available as
`errno.errorcode.keys()`. Symbols available can include:

errno.EPERM[Â¶](#errno.EPERM "Link to this definition")
:   Operation not permitted. This error is mapped to the exception
    [`PermissionError`](exceptions.html#PermissionError "PermissionError").

errno.ENOENT[Â¶](#errno.ENOENT "Link to this definition")
:   No such file or directory. This error is mapped to the exception
    [`FileNotFoundError`](exceptions.html#FileNotFoundError "FileNotFoundError").

errno.ESRCH[Â¶](#errno.ESRCH "Link to this definition")
:   No such process. This error is mapped to the exception
    [`ProcessLookupError`](exceptions.html#ProcessLookupError "ProcessLookupError").

errno.EINTR[Â¶](#errno.EINTR "Link to this definition")
:   Interrupted system call. This error is mapped to the exception
    [`InterruptedError`](exceptions.html#InterruptedError "InterruptedError").

errno.EIO[Â¶](#errno.EIO "Link to this definition")
:   I/O error

errno.ENXIO[Â¶](#errno.ENXIO "Link to this definition")
:   No such device or address

errno.E2BIG[Â¶](#errno.E2BIG "Link to this definition")
:   Arg list too long

errno.ENOEXEC[Â¶](#errno.ENOEXEC "Link to this definition")
:   Exec format error

errno.EBADF[Â¶](#errno.EBADF "Link to this definition")
:   Bad file number

errno.ECHILD[Â¶](#errno.ECHILD "Link to this definition")
:   No child processes. This error is mapped to the exception
    [`ChildProcessError`](exceptions.html#ChildProcessError "ChildProcessError").

errno.EAGAIN[Â¶](#errno.EAGAIN "Link to this definition")
:   Try again. This error is mapped to the exception [`BlockingIOError`](exceptions.html#BlockingIOError "BlockingIOError").

errno.ENOMEM[Â¶](#errno.ENOMEM "Link to this definition")
:   Out of memory

errno.EACCES[Â¶](#errno.EACCES "Link to this definition")
:   Permission denied. This error is mapped to the exception
    [`PermissionError`](exceptions.html#PermissionError "PermissionError").

errno.EFAULT[Â¶](#errno.EFAULT "Link to this definition")
:   Bad address

errno.ENOTBLK[Â¶](#errno.ENOTBLK "Link to this definition")
:   Block device required

errno.EBUSY[Â¶](#errno.EBUSY "Link to this definition")
:   Device or resource busy

errno.EEXIST[Â¶](#errno.EEXIST "Link to this definition")
:   File exists. This error is mapped to the exception
    [`FileExistsError`](exceptions.html#FileExistsError "FileExistsError").

errno.EXDEV[Â¶](#errno.EXDEV "Link to this definition")
:   Cross-device link

errno.ENODEV[Â¶](#errno.ENODEV "Link to this definition")
:   No such device

errno.ENOTDIR[Â¶](#errno.ENOTDIR "Link to this definition")
:   Not a directory. This error is mapped to the exception
    [`NotADirectoryError`](exceptions.html#NotADirectoryError "NotADirectoryError").

errno.EISDIR[Â¶](#errno.EISDIR "Link to this definition")
:   Is a directory. This error is mapped to the exception
    [`IsADirectoryError`](exceptions.html#IsADirectoryError "IsADirectoryError").

errno.EINVAL[Â¶](#errno.EINVAL "Link to this definition")
:   Invalid argument

errno.ENFILE[Â¶](#errno.ENFILE "Link to this definition")
:   File table overflow

errno.EMFILE[Â¶](#errno.EMFILE "Link to this definition")
:   Too many open files

errno.ENOTTY[Â¶](#errno.ENOTTY "Link to this definition")
:   Not a typewriter

errno.ETXTBSY[Â¶](#errno.ETXTBSY "Link to this definition")
:   Text file busy

errno.EFBIG[Â¶](#errno.EFBIG "Link to this definition")
:   File too large

errno.ENOSPC[Â¶](#errno.ENOSPC "Link to this definition")
:   No space left on device

errno.ESPIPE[Â¶](#errno.ESPIPE "Link to this definition")
:   Illegal seek

errno.EROFS[Â¶](#errno.EROFS "Link to this definition")
:   Read-only file system

errno.EMLINK[Â¶](#errno.EMLINK "Link to this definition")
:   Too many links

errno.EPIPE[Â¶](#errno.EPIPE "Link to this definition")
:   Broken pipe. This error is mapped to the exception
    [`BrokenPipeError`](exceptions.html#BrokenPipeError "BrokenPipeError").

errno.EDOM[Â¶](#errno.EDOM "Link to this definition")
:   Math argument out of domain of func

errno.ERANGE[Â¶](#errno.ERANGE "Link to this definition")
:   Math result not representable

errno.EDEADLK[Â¶](#errno.EDEADLK "Link to this definition")
:   Resource deadlock would occur

errno.ENAMETOOLONG[Â¶](#errno.ENAMETOOLONG "Link to this definition")
:   File name too long

errno.ENOLCK[Â¶](#errno.ENOLCK "Link to this definition")
:   No record locks available

errno.ENOSYS[Â¶](#errno.ENOSYS "Link to this definition")
:   Function not implemented

errno.ENOTEMPTY[Â¶](#errno.ENOTEMPTY "Link to this definition")
:   Directory not empty

errno.ELOOP[Â¶](#errno.ELOOP "Link to this definition")
:   Too many symbolic links encountered

errno.EWOULDBLOCK[Â¶](#errno.EWOULDBLOCK "Link to this definition")
:   Operation would block. This error is mapped to the exception
    [`BlockingIOError`](exceptions.html#BlockingIOError "BlockingIOError").

errno.ENOMSG[Â¶](#errno.ENOMSG "Link to this definition")
:   No message of desired type

errno.EIDRM[Â¶](#errno.EIDRM "Link to this definition")
:   Identifier removed

errno.ECHRNG[Â¶](#errno.ECHRNG "Link to this definition")
:   Channel number out of range

errno.EL2NSYNC[Â¶](#errno.EL2NSYNC "Link to this definition")
:   Level 2 not synchronized

errno.EL3HLT[Â¶](#errno.EL3HLT "Link to this definition")
:   Level 3 halted

errno.EL3RST[Â¶](#errno.EL3RST "Link to this definition")
:   Level 3 reset

errno.ELNRNG[Â¶](#errno.ELNRNG "Link to this definition")
:   Link number out of range

errno.EUNATCH[Â¶](#errno.EUNATCH "Link to this definition")
:   Protocol driver not attached

errno.ENOCSI[Â¶](#errno.ENOCSI "Link to this definition")
:   No CSI structure available

errno.EL2HLT[Â¶](#errno.EL2HLT "Link to this definition")
:   Level 2 halted

errno.EBADE[Â¶](#errno.EBADE "Link to this definition")
:   Invalid exchange

errno.EBADR[Â¶](#errno.EBADR "Link to this definition")
:   Invalid request descriptor

errno.EXFULL[Â¶](#errno.EXFULL "Link to this definition")
:   Exchange full

errno.ENOANO[Â¶](#errno.ENOANO "Link to this definition")
:   No anode

errno.EBADRQC[Â¶](#errno.EBADRQC "Link to this definition")
:   Invalid request code

errno.EBADSLT[Â¶](#errno.EBADSLT "Link to this definition")
:   Invalid slot

errno.EDEADLOCK[Â¶](#errno.EDEADLOCK "Link to this definition")
:   File locking deadlock error

errno.EBFONT[Â¶](#errno.EBFONT "Link to this definition")
:   Bad font file format

errno.ENOSTR[Â¶](#errno.ENOSTR "Link to this definition")
:   Device not a stream

errno.ENODATA[Â¶](#errno.ENODATA "Link to this definition")
:   No data available

errno.ETIME[Â¶](#errno.ETIME "Link to this definition")
:   Timer expired

errno.ENOSR[Â¶](#errno.ENOSR "Link to this definition")
:   Out of streams resources

errno.ENONET[Â¶](#errno.ENONET "Link to this definition")
:   Machine is not on the network

errno.ENOPKG[Â¶](#errno.ENOPKG "Link to this definition")
:   Package not installed

errno.EREMOTE[Â¶](#errno.EREMOTE "Link to this definition")
:   Object is remote

errno.ENOLINK[Â¶](#errno.ENOLINK "Link to this definition")
:   Link has been severed

errno.EADV[Â¶](#errno.EADV "Link to this definition")
:   Advertise error

errno.ESRMNT[Â¶](#errno.ESRMNT "Link to this definition")
:   Srmount error

errno.ECOMM[Â¶](#errno.ECOMM "Link to this definition")
:   Communication error on send

errno.EPROTO[Â¶](#errno.EPROTO "Link to this definition")
:   Protocol error

errno.EMULTIHOP[Â¶](#errno.EMULTIHOP "Link to this definition")
:   Multihop attempted

errno.EDOTDOT[Â¶](#errno.EDOTDOT "Link to this definition")
:   RFS specific error

errno.EBADMSG[Â¶](#errno.EBADMSG "Link to this definition")
:   Not a data message

errno.EOVERFLOW[Â¶](#errno.EOVERFLOW "Link to this definition")
:   Value too large for defined data type

errno.ENOTUNIQ[Â¶](#errno.ENOTUNIQ "Link to this definition")
:   Name not unique on network

errno.EBADFD[Â¶](#errno.EBADFD "Link to this definition")
:   File descriptor in bad state

errno.EREMCHG[Â¶](#errno.EREMCHG "Link to this definition")
:   Remote address changed

errno.ELIBACC[Â¶](#errno.ELIBACC "Link to this definition")
:   Can not access a needed shared library

errno.ELIBBAD[Â¶](#errno.ELIBBAD "Link to this definition")
:   Accessing a corrupted shared library

errno.ELIBSCN[Â¶](#errno.ELIBSCN "Link to this definition")
:   .lib section in a.out corrupted

errno.ELIBMAX[Â¶](#errno.ELIBMAX "Link to this definition")
:   Attempting to link in too many shared libraries

errno.ELIBEXEC[Â¶](#errno.ELIBEXEC "Link to this definition")
:   Cannot exec a shared library directly

errno.EILSEQ[Â¶](#errno.EILSEQ "Link to this definition")
:   Illegal byte sequence

errno.ERESTART[Â¶](#errno.ERESTART "Link to this definition")
:   Interrupted system call should be restarted

errno.ESTRPIPE[Â¶](#errno.ESTRPIPE "Link to this definition")
:   Streams pipe error

errno.EUSERS[Â¶](#errno.EUSERS "Link to this definition")
:   Too many users

errno.ENOTSOCK[Â¶](#errno.ENOTSOCK "Link to this definition")
:   Socket operation on non-socket

errno.EDESTADDRREQ[Â¶](#errno.EDESTADDRREQ "Link to this definition")
:   Destination address required

errno.EMSGSIZE[Â¶](#errno.EMSGSIZE "Link to this definition")
:   Message too long

errno.EPROTOTYPE[Â¶](#errno.EPROTOTYPE "Link to this definition")
:   Protocol wrong type for socket

errno.ENOPROTOOPT[Â¶](#errno.ENOPROTOOPT "Link to this definition")
:   Protocol not available

errno.EPROTONOSUPPORT[Â¶](#errno.EPROTONOSUPPORT "Link to this definition")
:   Protocol not supported

errno.ESOCKTNOSUPPORT[Â¶](#errno.ESOCKTNOSUPPORT "Link to this definition")
:   Socket type not supported

errno.EOPNOTSUPP[Â¶](#errno.EOPNOTSUPP "Link to this definition")
:   Operation not supported on transport endpoint

errno.ENOTSUP[Â¶](#errno.ENOTSUP "Link to this definition")
:   Operation not supported

    Added in version 3.2.

errno.EPFNOSUPPORT[Â¶](#errno.EPFNOSUPPORT "Link to this definition")
:   Protocol family not supported

errno.EAFNOSUPPORT[Â¶](#errno.EAFNOSUPPORT "Link to this definition")
:   Address family not supported by protocol

errno.EADDRINUSE[Â¶](#errno.EADDRINUSE "Link to this definition")
:   Address already in use

errno.EADDRNOTAVAIL[Â¶](#errno.EADDRNOTAVAIL "Link to this definition")
:   Cannot assign requested address

errno.ENETDOWN[Â¶](#errno.ENETDOWN "Link to this definition")
:   Network is down

errno.ENETUNREACH[Â¶](#errno.ENETUNREACH "Link to this definition")
:   Network is unreachable

errno.ENETRESET[Â¶](#errno.ENETRESET "Link to this definition")
:   Network dropped connection because of reset

errno.ECONNABORTED[Â¶](#errno.ECONNABORTED "Link to this definition")
:   Software caused connection abort. This error is mapped to the
    exception [`ConnectionAbortedError`](exceptions.html#ConnectionAbortedError "ConnectionAbortedError").

errno.ECONNRESET[Â¶](#errno.ECONNRESET "Link to this definition")
:   Connection reset by peer. This error is mapped to the exception
    [`ConnectionResetError`](exceptions.html#ConnectionResetError "ConnectionResetError").

errno.ENOBUFS[Â¶](#errno.ENOBUFS "Link to this definition")
:   No buffer space available

errno.EISCONN[Â¶](#errno.EISCONN "Link to this definition")
:   Transport endpoint is already connected

errno.ENOTCONN[Â¶](#errno.ENOTCONN "Link to this definition")
:   Transport endpoint is not connected

errno.ESHUTDOWN[Â¶](#errno.ESHUTDOWN "Link to this definition")
:   Cannot send after transport endpoint shutdown. This error is mapped
    to the exception [`BrokenPipeError`](exceptions.html#BrokenPipeError "BrokenPipeError").

errno.ETOOMANYREFS[Â¶](#errno.ETOOMANYREFS "Link to this definition")
:   Too many references: cannot splice

errno.ETIMEDOUT[Â¶](#errno.ETIMEDOUT "Link to this definition")
:   Connection timed out. This error is mapped to the exception
    [`TimeoutError`](exceptions.html#TimeoutError "TimeoutError").

errno.ECONNREFUSED[Â¶](#errno.ECONNREFUSED "Link to this definition")
:   Connection refused. This error is mapped to the exception
    [`ConnectionRefusedError`](exceptions.html#ConnectionRefusedError "ConnectionRefusedError").

errno.EHOSTDOWN[Â¶](#errno.EHOSTDOWN "Link to this definition")
:   Host is down

errno.EHOSTUNREACH[Â¶](#errno.EHOSTUNREACH "Link to this definition")
:   No route to host

errno.EHWPOISON[Â¶](#errno.EHWPOISON "Link to this definition")
:   Memory page has hardware error.

    Added in version 3.14.

errno.EALREADY[Â¶](#errno.EALREADY "Link to this definition")
:   Operation already in progress. This error is mapped to the
    exception [`BlockingIOError`](exceptions.html#BlockingIOError "BlockingIOError").

errno.EINPROGRESS[Â¶](#errno.EINPROGRESS "Link to this definition")
:   Operation now in progress. This error is mapped to the exception
    [`BlockingIOError`](exceptions.html#BlockingIOError "BlockingIOError").

errno.ESTALE[Â¶](#errno.ESTALE "Link to this definition")
:   Stale NFS file handle

errno.EUCLEAN[Â¶](#errno.EUCLEAN "Link to this definition")
:   Structure needs cleaning

errno.ENOTNAM[Â¶](#errno.ENOTNAM "Link to this definition")
:   Not a XENIX named type file

errno.ENAVAIL[Â¶](#errno.ENAVAIL "Link to this definition")
:   No XENIX semaphores available

errno.EISNAM[Â¶](#errno.EISNAM "Link to this definition")
:   Is a named type file

errno.EREMOTEIO[Â¶](#errno.EREMOTEIO "Link to this definition")
:   Remote I/O error

errno.EDQUOT[Â¶](#errno.EDQUOT "Link to this definition")
:   Quota exceeded

errno.EQFULL[Â¶](#errno.EQFULL "Link to this definition")
:   Interface output queue is full

    Added in version 3.11.

errno.ENOMEDIUM[Â¶](#errno.ENOMEDIUM "Link to this definition")
:   No medium found

errno.EMEDIUMTYPE[Â¶](#errno.EMEDIUMTYPE "Link to this definition")
:   Wrong medium type

errno.ENOKEY[Â¶](#errno.ENOKEY "Link to this definition")
:   Required key not available

errno.EKEYEXPIRED[Â¶](#errno.EKEYEXPIRED "Link to this definition")
:   Key has expired

errno.EKEYREVOKED[Â¶](#errno.EKEYREVOKED "Link to this definition")
:   Key has been revoked

errno.EKEYREJECTED[Â¶](#errno.EKEYREJECTED "Link to this definition")
:   Key was rejected by service

errno.ERFKILL[Â¶](#errno.ERFKILL "Link to this definition")
:   Operation not possible due to RF-kill

errno.ELOCKUNMAPPED[Â¶](#errno.ELOCKUNMAPPED "Link to this definition")
:   Locked lock was unmapped

errno.ENOTACTIVE[Â¶](#errno.ENOTACTIVE "Link to this definition")
:   Facility is not active

errno.EAUTH[Â¶](#errno.EAUTH "Link to this definition")
:   Authentication error

    Added in version 3.2.

errno.EBADARCH[Â¶](#errno.EBADARCH "Link to this definition")
:   Bad CPU type in executable

    Added in version 3.2.

errno.EBADEXEC[Â¶](#errno.EBADEXEC "Link to this definition")
:   Bad executable (or shared library)

    Added in version 3.2.

errno.EBADMACHO[Â¶](#errno.EBADMACHO "Link to this definition")
:   Malformed Mach-o file

    Added in version 3.2.

errno.EDEVERR[Â¶](#errno.EDEVERR "Link to this definition")
:   Device error

    Added in version 3.2.

errno.EFTYPE[Â¶](#errno.EFTYPE "Link to this definition")
:   Inappropriate file type or format

    Added in version 3.2.

errno.ENEEDAUTH[Â¶](#errno.ENEEDAUTH "Link to this definition")
:   Need authenticator

    Added in version 3.2.

errno.ENOATTR[Â¶](#errno.ENOATTR "Link to this definition")
:   Attribute not found

    Added in version 3.2.

errno.ENOPOLICY[Â¶](#errno.ENOPOLICY "Link to this definition")
:   Policy not found

    Added in version 3.2.

errno.EPROCLIM[Â¶](#errno.EPROCLIM "Link to this definition")
:   Too many processes

    Added in version 3.2.

errno.EPROCUNAVAIL[Â¶](#errno.EPROCUNAVAIL "Link to this definition")
:   Bad procedure for program

    Added in version 3.2.

errno.EPROGMISMATCH[Â¶](#errno.EPROGMISMATCH "Link to this definition")
:   Program version wrong

    Added in version 3.2.

errno.EPROGUNAVAIL[Â¶](#errno.EPROGUNAVAIL "Link to this definition")
:   RPC prog. not avail

    Added in version 3.2.

errno.EPWROFF[Â¶](#errno.EPWROFF "Link to this definition")
:   Device power is off

    Added in version 3.2.

errno.EBADRPC[Â¶](#errno.EBADRPC "Link to this definition")
:   RPC struct is bad

    Added in version 3.2.

errno.ERPCMISMATCH[Â¶](#errno.ERPCMISMATCH "Link to this definition")
:   RPC version wrong

    Added in version 3.2.

errno.ESHLIBVERS[Â¶](#errno.ESHLIBVERS "Link to this definition")
:   Shared library version mismatch

    Added in version 3.2.

errno.ENOTCAPABLE[Â¶](#errno.ENOTCAPABLE "Link to this definition")
:   Capabilities insufficient. This error is mapped to the exception
    [`PermissionError`](exceptions.html#PermissionError "PermissionError").

    [Availability](intro.html#availability): WASI, FreeBSD

    Added in version 3.11.1.

errno.ECANCELED[Â¶](#errno.ECANCELED "Link to this definition")
:   Operation canceled

    Added in version 3.2.

errno.EOWNERDEAD[Â¶](#errno.EOWNERDEAD "Link to this definition")
:   Owner died

    Added in version 3.2.

errno.ENOTRECOVERABLE[Â¶](#errno.ENOTRECOVERABLE "Link to this definition")
:   State not recoverable

    Added in version 3.2.
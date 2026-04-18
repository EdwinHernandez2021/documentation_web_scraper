# `winsound` â Sound-playing interface for Windows[Â¶](#module-winsound "Link to this heading")

---

The `winsound` module provides access to the basic sound-playing machinery
provided by Windows platforms. It includes functions and several constants.

[Availability](intro.html#availability): Windows.

winsound.Beep(*frequency*, *duration*)[Â¶](#winsound.Beep "Link to this definition")
:   Beep the PCâs speaker. The *frequency* parameter specifies frequency, in hertz,
    of the sound, and must be in the range 37 through 32,767. The *duration*
    parameter specifies the number of milliseconds the sound should last. If the
    system is not able to beep the speaker, [`RuntimeError`](exceptions.html#RuntimeError "RuntimeError") is raised.

winsound.PlaySound(*sound*, *flags*)[Â¶](#winsound.PlaySound "Link to this definition")
:   Call the underlying `PlaySound()` function from the Platform API. The
    *sound* parameter may be a filename, a system sound alias, audio data as a
    [bytes-like object](../glossary.html#term-bytes-like-object), or `None`. Its
    interpretation depends on the value of *flags*, which can be a bitwise ORed
    combination of the constants described below. If the *sound* parameter is
    `None`, any currently playing waveform sound is stopped. If the system
    indicates an error, [`RuntimeError`](exceptions.html#RuntimeError "RuntimeError") is raised.

winsound.MessageBeep(*type=MB\_OK*)[Â¶](#winsound.MessageBeep "Link to this definition")
:   Call the underlying `MessageBeep()` function from the Platform API. This
    plays a sound as specified in the registry. The *type* argument specifies which
    sound to play; possible values are `-1`, `MB_ICONASTERISK`,
    `MB_ICONEXCLAMATION`, `MB_ICONHAND`, `MB_ICONQUESTION`, and `MB_OK`, all
    described below. The value `-1` produces a âsimple beepâ; this is the final
    fallback if a sound cannot be played otherwise. If the system indicates an
    error, [`RuntimeError`](exceptions.html#RuntimeError "RuntimeError") is raised.

winsound.SND\_FILENAME[Â¶](#winsound.SND_FILENAME "Link to this definition")
:   The *sound* parameter is the name of a WAV file. Do not use with
    [`SND_ALIAS`](#winsound.SND_ALIAS "winsound.SND_ALIAS").

winsound.SND\_ALIAS[Â¶](#winsound.SND_ALIAS "Link to this definition")
:   The *sound* parameter is a sound association name from the registry. If the
    registry contains no such name, play the system default sound unless
    [`SND_NODEFAULT`](#winsound.SND_NODEFAULT "winsound.SND_NODEFAULT") is also specified. If no default sound is registered,
    raise [`RuntimeError`](exceptions.html#RuntimeError "RuntimeError"). Do not use with [`SND_FILENAME`](#winsound.SND_FILENAME "winsound.SND_FILENAME").

    All Win32 systems support at least the following; most systems support many
    more:

    | [`PlaySound()`](#winsound.PlaySound "winsound.PlaySound") *name* | Corresponding Control Panel Sound name |
    | --- | --- |
    | `'SystemAsterisk'` | Asterisk |
    | `'SystemExclamation'` | Exclamation |
    | `'SystemExit'` | Exit Windows |
    | `'SystemHand'` | Critical Stop |
    | `'SystemQuestion'` | Question |

    For example:

    ```
    import winsound
    # Play Windows exit sound.
    winsound.PlaySound("SystemExit", winsound.SND_ALIAS)

    # Probably play Windows default sound, if any is registered (because
    # "*" probably isn't the registered name of any sound).
    winsound.PlaySound("*", winsound.SND_ALIAS)
    ```

winsound.SND\_LOOP[Â¶](#winsound.SND_LOOP "Link to this definition")
:   Play the sound repeatedly. The [`SND_ASYNC`](#winsound.SND_ASYNC "winsound.SND_ASYNC") flag must also be used to
    avoid blocking. Cannot be used with [`SND_MEMORY`](#winsound.SND_MEMORY "winsound.SND_MEMORY").

winsound.SND\_MEMORY[Â¶](#winsound.SND_MEMORY "Link to this definition")
:   The *sound* parameter to [`PlaySound()`](#winsound.PlaySound "winsound.PlaySound") is a memory image of a WAV file, as a
    [bytes-like object](../glossary.html#term-bytes-like-object).

    Note

    This module does not support playing from a memory image asynchronously, so a
    combination of this flag and [`SND_ASYNC`](#winsound.SND_ASYNC "winsound.SND_ASYNC") will raise [`RuntimeError`](exceptions.html#RuntimeError "RuntimeError").

winsound.SND\_PURGE[Â¶](#winsound.SND_PURGE "Link to this definition")
:   Stop playing all instances of the specified sound.

    Note

    This flag is not supported on modern Windows platforms.

winsound.SND\_ASYNC[Â¶](#winsound.SND_ASYNC "Link to this definition")
:   Return immediately, allowing sounds to play asynchronously.

winsound.SND\_NODEFAULT[Â¶](#winsound.SND_NODEFAULT "Link to this definition")
:   If the specified sound cannot be found, do not play the system default sound.

winsound.SND\_NOSTOP[Â¶](#winsound.SND_NOSTOP "Link to this definition")
:   Do not interrupt sounds currently playing.

winsound.SND\_NOWAIT[Â¶](#winsound.SND_NOWAIT "Link to this definition")
:   Return immediately if the sound driver is busy.

    Note

    This flag is not supported on modern Windows platforms.

winsound.SND\_APPLICATION[Â¶](#winsound.SND_APPLICATION "Link to this definition")
:   The *sound* parameter is an application-specific alias in the registry.
    This flag can be combined with the [`SND_ALIAS`](#winsound.SND_ALIAS "winsound.SND_ALIAS") flag
    to specify an application-defined sound alias.

winsound.SND\_SENTRY[Â¶](#winsound.SND_SENTRY "Link to this definition")
:   Triggers a SoundSentry event when the sound is played.

    Added in version 3.14.

winsound.SND\_SYNC[Â¶](#winsound.SND_SYNC "Link to this definition")
:   The sound is played synchronously. This is the default behavior.

    Added in version 3.14.

winsound.SND\_SYSTEM[Â¶](#winsound.SND_SYSTEM "Link to this definition")
:   Assign the sound to the audio session for system notification sounds.

    Added in version 3.14.

winsound.MB\_ICONASTERISK[Â¶](#winsound.MB_ICONASTERISK "Link to this definition")
:   Play the `SystemDefault` sound.

winsound.MB\_ICONEXCLAMATION[Â¶](#winsound.MB_ICONEXCLAMATION "Link to this definition")
:   Play the `SystemExclamation` sound.

winsound.MB\_ICONHAND[Â¶](#winsound.MB_ICONHAND "Link to this definition")
:   Play the `SystemHand` sound.

winsound.MB\_ICONQUESTION[Â¶](#winsound.MB_ICONQUESTION "Link to this definition")
:   Play the `SystemQuestion` sound.

winsound.MB\_OK[Â¶](#winsound.MB_OK "Link to this definition")
:   Play the `SystemDefault` sound.

winsound.MB\_ICONERROR[Â¶](#winsound.MB_ICONERROR "Link to this definition")
:   Play the `SystemHand` sound.

    Added in version 3.14.

winsound.MB\_ICONINFORMATION[Â¶](#winsound.MB_ICONINFORMATION "Link to this definition")
:   Play the `SystemDefault` sound.

    Added in version 3.14.

winsound.MB\_ICONSTOP[Â¶](#winsound.MB_ICONSTOP "Link to this definition")
:   Play the `SystemHand` sound.

    Added in version 3.14.

winsound.MB\_ICONWARNING[Â¶](#winsound.MB_ICONWARNING "Link to this definition")
:   Play the `SystemExclamation` sound.

    Added in version 3.14.
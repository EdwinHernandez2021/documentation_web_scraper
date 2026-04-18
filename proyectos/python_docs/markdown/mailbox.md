# `mailbox` â Manipulate mailboxes in various formats[Â¶](#module-mailbox "Link to this heading")

**Source code:** [Lib/mailbox.py](https://github.com/python/cpython/tree/3.14/Lib/mailbox.py)

---

This module defines two classes, [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") and [`Message`](#mailbox.Message "mailbox.Message"), for
accessing and manipulating on-disk mailboxes and the messages they contain.
`Mailbox` offers a dictionary-like mapping from keys to messages.
`Message` extends the [`email.message`](email.message.html#module-email.message "email.message: The base class representing email messages.") moduleâs
[`Message`](email.compat32-message.html#email.message.Message "email.message.Message") class with format-specific state and behavior.
Supported mailbox formats are Maildir, mbox, MH, Babyl, and MMDF.

See also

Module [`email`](email.html#module-email "email: Package supporting the parsing, manipulating, and generating email messages.")
:   Represent and manipulate messages.

## `Mailbox` objects[Â¶](#mailbox-objects "Link to this heading")

*class* mailbox.Mailbox[Â¶](#mailbox.Mailbox "Link to this definition")
:   A mailbox, which may be inspected and modified.

    The `Mailbox` class defines an interface and is not intended to be
    instantiated. Instead, format-specific subclasses should inherit from
    `Mailbox` and your code should instantiate a particular subclass.

    The `Mailbox` interface is dictionary-like, with small keys
    corresponding to messages. Keys are issued by the `Mailbox` instance
    with which they will be used and are only meaningful to that `Mailbox`
    instance. A key continues to identify a message even if the corresponding
    message is modified, such as by replacing it with another message.

    Messages may be added to a `Mailbox` instance using the set-like
    method [`add()`](#mailbox.Mailbox.add "mailbox.Mailbox.add") and removed using a `del` statement or the set-like
    methods [`remove()`](#mailbox.Mailbox.remove "mailbox.Mailbox.remove") and [`discard()`](#mailbox.Mailbox.discard "mailbox.Mailbox.discard").

    `Mailbox` interface semantics differ from dictionary semantics in some
    noteworthy ways. Each time a message is requested, a new representation
    (typically a [`Message`](#mailbox.Message "mailbox.Message") instance) is generated based upon the current
    state of the mailbox. Similarly, when a message is added to a
    `Mailbox` instance, the provided message representationâs contents are
    copied. In neither case is a reference to the message representation kept by
    the `Mailbox` instance.

    The default `Mailbox` [iterator](../glossary.html#term-iterator) iterates over message
    representations, not keys as the default [`dictionary`](stdtypes.html#dict "dict")
    iterator does. Moreover, modification of a
    mailbox during iteration is safe and well-defined. Messages added to the
    mailbox after an iterator is created will not be seen by the
    iterator. Messages removed from the mailbox before the iterator yields them
    will be silently skipped, though using a key from an iterator may result in a
    [`KeyError`](exceptions.html#KeyError "KeyError") exception if the corresponding message is subsequently
    removed.

    Warning

    Be very cautious when modifying mailboxes that might be simultaneously
    changed by some other process. The safest mailbox format to use for such
    tasks is [`Maildir`](#mailbox.Maildir "mailbox.Maildir"); try to avoid using single-file formats such as
    [`mbox`](#mailbox.mbox "mailbox.mbox") for
    concurrent writing. If youâre modifying a mailbox, you *must* lock it by
    calling the [`lock()`](#mailbox.Mailbox.lock "mailbox.Mailbox.lock") and [`unlock()`](#mailbox.Mailbox.unlock "mailbox.Mailbox.unlock") methods *before* reading any
    messages in the file or making any changes by adding or deleting a
    message. Failing to lock the mailbox runs the risk of losing messages or
    corrupting the entire mailbox.

    `Mailbox` instances have the following methods:

    add(*message*)[Â¶](#mailbox.Mailbox.add "Link to this definition")
    :   Add *message* to the mailbox and return the key that has been assigned to
        it.

        Parameter *message* may be a [`Message`](#mailbox.Message "mailbox.Message") instance, an
        [`email.message.Message`](email.compat32-message.html#email.message.Message "email.message.Message") instance, a string, a byte string, or a
        file-like object (which should be open in binary mode). If *message* is
        an instance of the
        appropriate format-specific `Message` subclass (e.g., if itâs an
        [`mboxMessage`](#mailbox.mboxMessage "mailbox.mboxMessage") instance and this is an [`mbox`](#mailbox.mbox "mailbox.mbox") instance), its
        format-specific information is used. Otherwise, reasonable defaults for
        format-specific information are used.

        Changed in version 3.2: Support for binary input was added.

    remove(*key*)[Â¶](#mailbox.Mailbox.remove "Link to this definition")

    \_\_delitem\_\_(*key*)[Â¶](#mailbox.Mailbox.__delitem__ "Link to this definition")

    discard(*key*)[Â¶](#mailbox.Mailbox.discard "Link to this definition")
    :   Delete the message corresponding to *key* from the mailbox.

        If no such message exists, a [`KeyError`](exceptions.html#KeyError "KeyError") exception is raised if the
        method was called as `remove()` or `__delitem__()` but no
        exception is raised if the method was called as `discard()`. The
        behavior of `discard()` may be preferred if the underlying mailbox
        format supports concurrent modification by other processes.

    \_\_setitem\_\_(*key*, *message*)[Â¶](#mailbox.Mailbox.__setitem__ "Link to this definition")
    :   Replace the message corresponding to *key* with *message*. Raise a
        [`KeyError`](exceptions.html#KeyError "KeyError") exception if no message already corresponds to *key*.

        As with [`add()`](#mailbox.Mailbox.add "mailbox.Mailbox.add"), parameter *message* may be a [`Message`](#mailbox.Message "mailbox.Message")
        instance, an [`email.message.Message`](email.compat32-message.html#email.message.Message "email.message.Message") instance, a string, a byte
        string, or a file-like object (which should be open in binary mode). If
        *message* is an
        instance of the appropriate format-specific `Message` subclass
        (e.g., if itâs an [`mboxMessage`](#mailbox.mboxMessage "mailbox.mboxMessage") instance and this is an
        [`mbox`](#mailbox.mbox "mailbox.mbox") instance), its format-specific information is
        used. Otherwise, the format-specific information of the message that
        currently corresponds to *key* is left unchanged.

    iterkeys()[Â¶](#mailbox.Mailbox.iterkeys "Link to this definition")
    :   Return an [iterator](../glossary.html#term-iterator) over all keys

    keys()[Â¶](#mailbox.Mailbox.keys "Link to this definition")
    :   The same as [`iterkeys()`](#mailbox.Mailbox.iterkeys "mailbox.Mailbox.iterkeys"), except that a [`list`](stdtypes.html#list "list") is returned
        rather than an [iterator](../glossary.html#term-iterator)

    itervalues()[Â¶](#mailbox.Mailbox.itervalues "Link to this definition")

    \_\_iter\_\_()[Â¶](#mailbox.Mailbox.__iter__ "Link to this definition")
    :   Return an [iterator](../glossary.html#term-iterator) over representations of all messages.
        The messages are represented
        as instances of the appropriate format-specific [`Message`](#mailbox.Message "mailbox.Message") subclass
        unless a custom message factory was specified when the `Mailbox`
        instance was initialized.

        Note

        The behavior of `__iter__()` is unlike that of dictionaries, which
        iterate over keys.

    values()[Â¶](#mailbox.Mailbox.values "Link to this definition")
    :   The same as [`itervalues()`](#mailbox.Mailbox.itervalues "mailbox.Mailbox.itervalues"), except that a [`list`](stdtypes.html#list "list") is returned
        rather than an [iterator](../glossary.html#term-iterator)

    iteritems()[Â¶](#mailbox.Mailbox.iteritems "Link to this definition")
    :   Return an [iterator](../glossary.html#term-iterator) over (*key*, *message*) pairs, where *key* is
        a key and *message* is a message representation. The messages are
        represented as instances of the appropriate format-specific
        [`Message`](#mailbox.Message "mailbox.Message") subclass unless a custom message factory was specified
        when the `Mailbox` instance was initialized.

    items()[Â¶](#mailbox.Mailbox.items "Link to this definition")
    :   The same as [`iteritems()`](#mailbox.Mailbox.iteritems "mailbox.Mailbox.iteritems"), except that a [`list`](stdtypes.html#list "list") of pairs is
        returned rather than an [iterator](../glossary.html#term-iterator) of pairs.

    get(*key*, *default=None*)[Â¶](#mailbox.Mailbox.get "Link to this definition")

    \_\_getitem\_\_(*key*)[Â¶](#mailbox.Mailbox.__getitem__ "Link to this definition")
    :   Return a representation of the message corresponding to *key*. If no such
        message exists, *default* is returned if the method was called as
        `get()` and a [`KeyError`](exceptions.html#KeyError "KeyError") exception is raised if the method was
        called as `__getitem__()`. The message is represented as an instance
        of the appropriate format-specific [`Message`](#mailbox.Message "mailbox.Message") subclass unless a
        custom message factory was specified when the `Mailbox` instance
        was initialized.

    get\_message(*key*)[Â¶](#mailbox.Mailbox.get_message "Link to this definition")
    :   Return a representation of the message corresponding to *key* as an
        instance of the appropriate format-specific [`Message`](#mailbox.Message "mailbox.Message") subclass, or
        raise a [`KeyError`](exceptions.html#KeyError "KeyError") exception if no such message exists.

    get\_bytes(*key*)[Â¶](#mailbox.Mailbox.get_bytes "Link to this definition")
    :   Return a byte representation of the message corresponding to *key*, or
        raise a [`KeyError`](exceptions.html#KeyError "KeyError") exception if no such message exists.

        Added in version 3.2.

    get\_string(*key*)[Â¶](#mailbox.Mailbox.get_string "Link to this definition")
    :   Return a string representation of the message corresponding to *key*, or
        raise a [`KeyError`](exceptions.html#KeyError "KeyError") exception if no such message exists. The
        message is processed through [`email.message.Message`](email.compat32-message.html#email.message.Message "email.message.Message") to
        convert it to a 7bit clean representation.

    get\_file(*key*)[Â¶](#mailbox.Mailbox.get_file "Link to this definition")
    :   Return a [file-like](../glossary.html#term-file-like-object) representation of the
        message corresponding to *key*,
        or raise a [`KeyError`](exceptions.html#KeyError "KeyError") exception if no such message exists. The
        file-like object behaves as if open in binary mode. This file should be
        closed once it is no longer needed.

        Changed in version 3.2: The file object really is a [binary file](../glossary.html#term-binary-file); previously it was
        incorrectly returned in text mode. Also, the [file-like object](../glossary.html#term-file-like-object)
        now supports the [context manager](../glossary.html#term-context-manager) protocol: you can use a
        [`with`](../reference/compound_stmts.html#with) statement to automatically close it.

        Note

        Unlike other representations of messages,
        [file-like](../glossary.html#term-file-like-object) representations are not
        necessarily independent of the `Mailbox` instance that
        created them or of the underlying mailbox. More specific documentation
        is provided by each subclass.

    \_\_contains\_\_(*key*)[Â¶](#mailbox.Mailbox.__contains__ "Link to this definition")
    :   Return `True` if *key* corresponds to a message, `False` otherwise.

    \_\_len\_\_()[Â¶](#mailbox.Mailbox.__len__ "Link to this definition")
    :   Return a count of messages in the mailbox.

    clear()[Â¶](#mailbox.Mailbox.clear "Link to this definition")
    :   Delete all messages from the mailbox.

    pop(*key*, *default=None*)[Â¶](#mailbox.Mailbox.pop "Link to this definition")
    :   Return a representation of the message corresponding to *key* and delete
        the message. If no such message exists, return *default*. The message is
        represented as an instance of the appropriate format-specific
        [`Message`](#mailbox.Message "mailbox.Message") subclass unless a custom message factory was specified
        when the `Mailbox` instance was initialized.

    popitem()[Â¶](#mailbox.Mailbox.popitem "Link to this definition")
    :   Return an arbitrary (*key*, *message*) pair, where *key* is a key and
        *message* is a message representation, and delete the corresponding
        message. If the mailbox is empty, raise a [`KeyError`](exceptions.html#KeyError "KeyError") exception. The
        message is represented as an instance of the appropriate format-specific
        [`Message`](#mailbox.Message "mailbox.Message") subclass unless a custom message factory was specified
        when the `Mailbox` instance was initialized.

    update(*arg*)[Â¶](#mailbox.Mailbox.update "Link to this definition")
    :   Parameter *arg* should be a *key*-to-*message* mapping or an iterable of
        (*key*, *message*) pairs. Updates the mailbox so that, for each given
        *key* and *message*, the message corresponding to *key* is set to
        *message* as if by using [`__setitem__()`](#mailbox.Mailbox.__setitem__ "mailbox.Mailbox.__setitem__"). As with `__setitem__()`,
        each *key* must already correspond to a message in the mailbox or else a
        [`KeyError`](exceptions.html#KeyError "KeyError") exception will be raised, so in general it is incorrect
        for *arg* to be a `Mailbox` instance.

        Note

        Unlike with dictionaries, keyword arguments are not supported.

    flush()[Â¶](#mailbox.Mailbox.flush "Link to this definition")
    :   Write any pending changes to the filesystem. For some `Mailbox`
        subclasses, changes are always written immediately and `flush()` does
        nothing, but you should still make a habit of calling this method.

    lock()[Â¶](#mailbox.Mailbox.lock "Link to this definition")
    :   Acquire an exclusive advisory lock on the mailbox so that other processes
        know not to modify it. An [`ExternalClashError`](#mailbox.ExternalClashError "mailbox.ExternalClashError") is raised if the lock
        is not available. The particular locking mechanisms used depend upon the
        mailbox format. You should *always* lock the mailbox before making any
        modifications to its contents.

    unlock()[Â¶](#mailbox.Mailbox.unlock "Link to this definition")
    :   Release the lock on the mailbox, if any.

    close()[Â¶](#mailbox.Mailbox.close "Link to this definition")
    :   Flush the mailbox, unlock it if necessary, and close any open files. For
        some `Mailbox` subclasses, this method does nothing.

### `Maildir` objects[Â¶](#maildir-objects "Link to this heading")

*class* mailbox.Maildir(*dirname*, *factory=None*, *create=True*)[Â¶](#mailbox.Maildir "Link to this definition")
:   A subclass of [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") for mailboxes in Maildir format. Parameter
    *factory* is a callable object that accepts a file-like message representation
    (which behaves as if opened in binary mode) and returns a custom representation.
    If *factory* is `None`, [`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") is used as the default message
    representation. If *create* is `True`, the mailbox is created if it does not
    exist.

    If *create* is `True` and the *dirname* path exists, it will be treated as
    an existing maildir without attempting to verify its directory layout.

    It is for historical reasons that *dirname* is named as such rather than *path*.

    Maildir is a directory-based mailbox format invented for the qmail mail
    transfer agent and now widely supported by other programs. Messages in a
    Maildir mailbox are stored in separate files within a common directory
    structure. This design allows Maildir mailboxes to be accessed and modified
    by multiple unrelated programs without data corruption, so file locking is
    unnecessary.

    Maildir mailboxes contain three subdirectories, namely: `tmp`,
    `new`, and `cur`. Messages are created momentarily in the
    `tmp` subdirectory and then moved to the `new` subdirectory to
    finalize delivery. A mail user agent may subsequently move the message to the
    `cur` subdirectory and store information about the state of the message
    in a special âinfoâ section appended to its file name.

    Folders of the style introduced by the Courier mail transfer agent are also
    supported. Any subdirectory of the main mailbox is considered a folder if
    `'.'` is the first character in its name. Folder names are represented by
    `Maildir` without the leading `'.'`. Each folder is itself a Maildir
    mailbox but should not contain other folders. Instead, a logical nesting is
    indicated using `'.'` to delimit levels, e.g., âArchived.2005.07â.

    colon[Â¶](#mailbox.Maildir.colon "Link to this definition")
    :   The Maildir specification requires the use of a colon (`':'`) in certain
        message file names. However, some operating systems do not permit this
        character in file names, If you wish to use a Maildir-like format on such
        an operating system, you should specify another character to use
        instead. The exclamation point (`'!'`) is a popular choice. For
        example:

        ```
        import mailbox
        mailbox.Maildir.colon = '!'
        ```

        The `colon` attribute may also be set on a per-instance basis.

    Changed in version 3.13: `Maildir` now ignores files with a leading dot.

    `Maildir` instances have all of the methods of [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") in
    addition to the following:

    list\_folders()[Â¶](#mailbox.Maildir.list_folders "Link to this definition")
    :   Return a list of the names of all folders.

    get\_folder(*folder*)[Â¶](#mailbox.Maildir.get_folder "Link to this definition")
    :   Return a `Maildir` instance representing the folder whose name is
        *folder*. A [`NoSuchMailboxError`](#mailbox.NoSuchMailboxError "mailbox.NoSuchMailboxError") exception is raised if the folder
        does not exist.

    add\_folder(*folder*)[Â¶](#mailbox.Maildir.add_folder "Link to this definition")
    :   Create a folder whose name is *folder* and return a `Maildir`
        instance representing it.

    remove\_folder(*folder*)[Â¶](#mailbox.Maildir.remove_folder "Link to this definition")
    :   Delete the folder whose name is *folder*. If the folder contains any
        messages, a [`NotEmptyError`](#mailbox.NotEmptyError "mailbox.NotEmptyError") exception will be raised and the folder
        will not be deleted.

    clean()[Â¶](#mailbox.Maildir.clean "Link to this definition")
    :   Delete temporary files from the mailbox that have not been accessed in the
        last 36 hours. The Maildir specification says that mail-reading programs
        should do this occasionally.

    get\_flags(*key*)[Â¶](#mailbox.Maildir.get_flags "Link to this definition")
    :   Return as a string the flags that are set on the message
        corresponding to *key*.
        This is the same as `get_message(key).get_flags()` but much
        faster, because it does not open the message file.
        Use this method when iterating over the keys to determine which
        messages are interesting to get.

        If you do have a [`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") object, use
        its [`get_flags()`](#mailbox.MaildirMessage.get_flags "mailbox.MaildirMessage.get_flags") method instead, because
        changes made by the messageâs [`set_flags()`](#mailbox.MaildirMessage.set_flags "mailbox.MaildirMessage.set_flags"),
        [`add_flag()`](#mailbox.MaildirMessage.add_flag "mailbox.MaildirMessage.add_flag") and [`remove_flag()`](#mailbox.MaildirMessage.remove_flag "mailbox.MaildirMessage.remove_flag")
        methods are not reflected here until the mailboxâs
        [`__setitem__()`](#mailbox.Maildir.__setitem__ "mailbox.Maildir.__setitem__") method is called.

        Added in version 3.13.

    set\_flags(*key*, *flags*)[Â¶](#mailbox.Maildir.set_flags "Link to this definition")
    :   On the message corresponding to *key*, set the flags specified
        by *flags* and unset all others.
        Calling `some_mailbox.set_flags(key, flags)` is similar to

        ```
        one_message = some_mailbox.get_message(key)
        one_message.set_flags(flags)
        some_mailbox[key] = one_message
        ```

        but faster, because it does not open the message file.

        If you do have a [`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") object, use
        its [`set_flags()`](#mailbox.MaildirMessage.set_flags "mailbox.MaildirMessage.set_flags") method instead, because
        changes made with this mailbox method will not be visible to the
        message objectâs method, [`get_flags()`](#mailbox.MaildirMessage.get_flags "mailbox.MaildirMessage.get_flags").

        Added in version 3.13.

    add\_flag(*key*, *flag*)[Â¶](#mailbox.Maildir.add_flag "Link to this definition")
    :   On the message corresponding to *key*, set the flags specified
        by *flag* without changing other flags. To add more than one
        flag at a time, *flag* may be a string of more than one character.

        Considerations for using this method versus the message objectâs
        [`add_flag()`](#mailbox.MaildirMessage.add_flag "mailbox.MaildirMessage.add_flag") method are similar to
        those for [`set_flags()`](#mailbox.Maildir.set_flags "mailbox.Maildir.set_flags"); see the discussion there.

        Added in version 3.13.

    remove\_flag(*key*, *flag*)[Â¶](#mailbox.Maildir.remove_flag "Link to this definition")
    :   On the message corresponding to *key*, unset the flags specified
        by *flag* without changing other flags. To remove more than one
        flag at a time, *flag* may be a string of more than one character.

        Considerations for using this method versus the message objectâs
        [`remove_flag()`](#mailbox.MaildirMessage.remove_flag "mailbox.MaildirMessage.remove_flag") method are similar to
        those for [`set_flags()`](#mailbox.Maildir.set_flags "mailbox.Maildir.set_flags"); see the discussion there.

        Added in version 3.13.

    get\_info(*key*)[Â¶](#mailbox.Maildir.get_info "Link to this definition")
    :   Return a string containing the info for the message
        corresponding to *key*.
        This is the same as `get_message(key).get_info()` but much
        faster, because it does not open the message file.
        Use this method when iterating over the keys to determine which
        messages are interesting to get.

        If you do have a [`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") object, use
        its [`get_info()`](#mailbox.MaildirMessage.get_info "mailbox.MaildirMessage.get_info") method instead, because
        changes made by the messageâs [`set_info()`](#mailbox.MaildirMessage.set_info "mailbox.MaildirMessage.set_info") method
        are not reflected here until the mailboxâs [`__setitem__()`](#mailbox.Maildir.__setitem__ "mailbox.Maildir.__setitem__") method
        is called.

        Added in version 3.13.

    set\_info(*key*, *info*)[Â¶](#mailbox.Maildir.set_info "Link to this definition")
    :   Set the info of the message corresponding to *key* to *info*.
        Calling `some_mailbox.set_info(key, flags)` is similar to

        ```
        one_message = some_mailbox.get_message(key)
        one_message.set_info(info)
        some_mailbox[key] = one_message
        ```

        but faster, because it does not open the message file.

        If you do have a [`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") object, use
        its [`set_info()`](#mailbox.MaildirMessage.set_info "mailbox.MaildirMessage.set_info") method instead, because
        changes made with this mailbox method will not be visible to the
        message objectâs method, [`get_info()`](#mailbox.MaildirMessage.get_info "mailbox.MaildirMessage.get_info").

        Added in version 3.13.

    Some [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") methods implemented by `Maildir` deserve special
    remarks:

    add(*message*)[Â¶](#mailbox.Maildir.add "Link to this definition")

    \_\_setitem\_\_(*key*, *message*)[Â¶](#mailbox.Maildir.__setitem__ "Link to this definition")

    update(*arg*)[Â¶](#mailbox.Maildir.update "Link to this definition")
    :   Warning

        These methods generate unique file names based upon the current process
        ID. When using multiple threads, undetected name clashes may occur and
        cause corruption of the mailbox unless threads are coordinated to avoid
        using these methods to manipulate the same mailbox simultaneously.

    flush()[Â¶](#mailbox.Maildir.flush "Link to this definition")
    :   All changes to Maildir mailboxes are immediately applied, so this method
        does nothing.

    lock()[Â¶](#mailbox.Maildir.lock "Link to this definition")

    unlock()[Â¶](#mailbox.Maildir.unlock "Link to this definition")
    :   Maildir mailboxes do not support (or require) locking, so these methods do
        nothing.

    close()[Â¶](#mailbox.Maildir.close "Link to this definition")
    :   `Maildir` instances do not keep any open files and the underlying
        mailboxes do not support locking, so this method does nothing.

    get\_file(*key*)[Â¶](#mailbox.Maildir.get_file "Link to this definition")
    :   Depending upon the host platform, it may not be possible to modify or
        remove the underlying message while the returned file remains open.

See also

[maildir man page from Courier](https://www.courier-mta.org/maildir.html)
:   A specification of the format. Describes a common extension for
    supporting folders.

[Using maildir format](https://cr.yp.to/proto/maildir.html)
:   Notes on Maildir by its inventor. Includes an updated name-creation scheme and
    details on âinfoâ semantics.

### `mbox` objects[Â¶](#mbox-objects "Link to this heading")

*class* mailbox.mbox(*path*, *factory=None*, *create=True*)[Â¶](#mailbox.mbox "Link to this definition")
:   A subclass of [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") for mailboxes in mbox format. Parameter *factory*
    is a callable object that accepts a file-like message representation (which
    behaves as if opened in binary mode) and returns a custom representation. If
    *factory* is `None`, [`mboxMessage`](#mailbox.mboxMessage "mailbox.mboxMessage") is used as the default message
    representation. If *create* is `True`, the mailbox is created if it does not
    exist.

    The mbox format is the classic format for storing mail on Unix systems. All
    messages in an mbox mailbox are stored in a single file with the beginning of
    each message indicated by a line whose first five characters are âFrom â.

    Several variations of the mbox format exist to address perceived shortcomings in
    the original. In the interest of compatibility, `mbox` implements the
    original format, which is sometimes referred to as *mboxo*. This means that
    the *Content-Length* header, if present, is ignored and that any
    occurrences of âFrom â at the beginning of a line in a message body are
    transformed to â>From â when storing the message, although occurrences of â>From
    â are not transformed to âFrom â when reading the message.

    Some [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") methods implemented by `mbox` deserve special
    remarks:

    get\_bytes(*key*, *from\_=False*)[Â¶](#mailbox.mbox.get_bytes "Link to this definition")
    :   Note: This method has an extra parameter (*from\_*) compared with other classes.
        The first line of an mbox file entry is the Unix âFrom â line.
        If *from\_* is False, the first line of the file is dropped.

    get\_file(*key*, *from\_=False*)[Â¶](#mailbox.mbox.get_file "Link to this definition")
    :   Using the file after calling [`flush()`](#mailbox.Mailbox.flush "mailbox.Mailbox.flush") or
        [`close()`](#mailbox.Mailbox.close "mailbox.Mailbox.close") on the `mbox` instance may yield
        unpredictable results or raise an exception.

        Note: This method has an extra parameter (*from\_*) compared with other classes.
        The first line of an mbox file entry is the Unix âFrom â line.
        If *from\_* is False, the first line of the file is dropped.

    get\_string(*key*, *from\_=False*)[Â¶](#mailbox.mbox.get_string "Link to this definition")
    :   Note: This method has an extra parameter (*from\_*) compared with other classes.
        The first line of an mbox file entry is the Unix âFrom â line.
        If *from\_* is False, the first line of the file is dropped.

    lock()[Â¶](#mailbox.mbox.lock "Link to this definition")

    unlock()[Â¶](#mailbox.mbox.unlock "Link to this definition")
    :   Three locking mechanisms are usedâdot locking and, if available, the
        `flock()` and `lockf()` system calls.

See also

[mbox man page from tin](http://www.tin.org/bin/man.cgi?section=5&topic=mbox)
:   A specification of the format, with details on locking.

[Configuring Netscape Mail on Unix: Why The Content-Length Format is Bad](https://www.jwz.org/doc/content-length.html)
:   An argument for using the original mbox format rather than a variation.

[âmboxâ is a family of several mutually incompatible mailbox formats](https://www.loc.gov/preservation/digital/formats/fdd/fdd000383.shtml)
:   A history of mbox variations.

### `MH` objects[Â¶](#mh-objects "Link to this heading")

*class* mailbox.MH(*path*, *factory=None*, *create=True*)[Â¶](#mailbox.MH "Link to this definition")
:   A subclass of [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") for mailboxes in MH format. Parameter *factory*
    is a callable object that accepts a file-like message representation (which
    behaves as if opened in binary mode) and returns a custom representation. If
    *factory* is `None`, [`MHMessage`](#mailbox.MHMessage "mailbox.MHMessage") is used as the default message
    representation. If *create* is `True`, the mailbox is created if it does not
    exist.

    MH is a directory-based mailbox format invented for the MH Message Handling
    System, a mail user agent. Each message in an MH mailbox resides in its own
    file. An MH mailbox may contain other MH mailboxes (called *folders*) in
    addition to messages. Folders may be nested indefinitely. MH mailboxes also
    support *sequences*, which are named lists used to logically group
    messages without moving them to sub-folders. Sequences are defined in a file
    called `.mh_sequences` in each folder.

    The `MH` class manipulates MH mailboxes, but it does not attempt to
    emulate all of **mh**âs behaviors. In particular, it does not modify
    and is not affected by the `context` or `.mh_profile` files that
    are used by **mh** to store its state and configuration.

    `MH` instances have all of the methods of [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") in addition
    to the following:

    Changed in version 3.13: Supported folders that donât contain a `.mh_sequences` file.

    list\_folders()[Â¶](#mailbox.MH.list_folders "Link to this definition")
    :   Return a list of the names of all folders.

    get\_folder(*folder*)[Â¶](#mailbox.MH.get_folder "Link to this definition")
    :   Return an `MH` instance representing the folder whose name is
        *folder*. A [`NoSuchMailboxError`](#mailbox.NoSuchMailboxError "mailbox.NoSuchMailboxError") exception is raised if the folder
        does not exist.

    add\_folder(*folder*)[Â¶](#mailbox.MH.add_folder "Link to this definition")
    :   Create a folder whose name is *folder* and return an `MH` instance
        representing it.

    remove\_folder(*folder*)[Â¶](#mailbox.MH.remove_folder "Link to this definition")
    :   Delete the folder whose name is *folder*. If the folder contains any
        messages, a [`NotEmptyError`](#mailbox.NotEmptyError "mailbox.NotEmptyError") exception will be raised and the folder
        will not be deleted.

    get\_sequences()[Â¶](#mailbox.MH.get_sequences "Link to this definition")
    :   Return a dictionary of sequence names mapped to key lists. If there are no
        sequences, the empty dictionary is returned.

    set\_sequences(*sequences*)[Â¶](#mailbox.MH.set_sequences "Link to this definition")
    :   Re-define the sequences that exist in the mailbox based upon *sequences*,
        a dictionary of names mapped to key lists, like returned by
        [`get_sequences()`](#mailbox.MH.get_sequences "mailbox.MH.get_sequences").

    pack()[Â¶](#mailbox.MH.pack "Link to this definition")
    :   Rename messages in the mailbox as necessary to eliminate gaps in
        numbering. Entries in the sequences list are updated correspondingly.

        Note

        Already-issued keys are invalidated by this operation and should not be
        subsequently used.

    Some [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") methods implemented by `MH` deserve special
    remarks:

    remove(*key*)[Â¶](#mailbox.MH.remove "Link to this definition")

    \_\_delitem\_\_(*key*)[Â¶](#mailbox.MH.__delitem__ "Link to this definition")

    discard(*key*)[Â¶](#mailbox.MH.discard "Link to this definition")
    :   These methods immediately delete the message. The MH convention of marking
        a message for deletion by prepending a comma to its name is not used.

    lock()[Â¶](#mailbox.MH.lock "Link to this definition")

    unlock()[Â¶](#mailbox.MH.unlock "Link to this definition")
    :   Three locking mechanisms are usedâdot locking and, if available, the
        `flock()` and `lockf()` system calls. For MH mailboxes, locking
        the mailbox means locking the `.mh_sequences` file and, only for the
        duration of any operations that affect them, locking individual message
        files.

    get\_file(*key*)[Â¶](#mailbox.MH.get_file "Link to this definition")
    :   Depending upon the host platform, it may not be possible to remove the
        underlying message while the returned file remains open.

    flush()[Â¶](#mailbox.MH.flush "Link to this definition")
    :   All changes to MH mailboxes are immediately applied, so this method does
        nothing.

    close()[Â¶](#mailbox.MH.close "Link to this definition")
    :   `MH` instances do not keep any open files, so this method is
        equivalent to [`unlock()`](#mailbox.MH.unlock "mailbox.MH.unlock").

See also

[nmh - Message Handling System](https://www.nongnu.org/nmh/)
:   Home page of **nmh**, an updated version of the original **mh**.

[MH & nmh: Email for Users & Programmers](https://rand-mh.sourceforge.io/book/)
:   A GPL-licensed book on **mh** and **nmh**, with some information
    on the mailbox format.

### `Babyl` objects[Â¶](#babyl-objects "Link to this heading")

*class* mailbox.Babyl(*path*, *factory=None*, *create=True*)[Â¶](#mailbox.Babyl "Link to this definition")
:   A subclass of [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") for mailboxes in Babyl format. Parameter
    *factory* is a callable object that accepts a file-like message representation
    (which behaves as if opened in binary mode) and returns a custom representation.
    If *factory* is `None`, [`BabylMessage`](#mailbox.BabylMessage "mailbox.BabylMessage") is used as the default message
    representation. If *create* is `True`, the mailbox is created if it does not
    exist.

    Babyl is a single-file mailbox format used by the Rmail mail user agent
    included with Emacs. The beginning of a message is indicated by a line
    containing the two characters Control-Underscore (`'\037'`) and Control-L
    (`'\014'`). The end of a message is indicated by the start of the next
    message or, in the case of the last message, a line containing a
    Control-Underscore (`'\037'`) character.

    Messages in a Babyl mailbox have two sets of headers, original headers and
    so-called visible headers. Visible headers are typically a subset of the
    original headers that have been reformatted or abridged to be more
    attractive. Each message in a Babyl mailbox also has an accompanying list of
    *labels*, or short strings that record extra information about the
    message, and a list of all user-defined labels found in the mailbox is kept
    in the Babyl options section.

    `Babyl` instances have all of the methods of [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") in
    addition to the following:

    get\_labels()[Â¶](#mailbox.Babyl.get_labels "Link to this definition")
    :   Return a list of the names of all user-defined labels used in the mailbox.

        Note

        The actual messages are inspected to determine which labels exist in
        the mailbox rather than consulting the list of labels in the Babyl
        options section, but the Babyl section is updated whenever the mailbox
        is modified.

    Some [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") methods implemented by `Babyl` deserve special
    remarks:

    get\_file(*key*)[Â¶](#mailbox.Babyl.get_file "Link to this definition")
    :   In Babyl mailboxes, the headers of a message are not stored contiguously
        with the body of the message. To generate a file-like representation, the
        headers and body are copied together into an [`io.BytesIO`](io.html#io.BytesIO "io.BytesIO") instance,
        which has an API identical to that of a
        file. As a result, the file-like object is truly independent of the
        underlying mailbox but does not save memory compared to a string
        representation.

    lock()[Â¶](#mailbox.Babyl.lock "Link to this definition")

    unlock()[Â¶](#mailbox.Babyl.unlock "Link to this definition")
    :   Three locking mechanisms are usedâdot locking and, if available, the
        `flock()` and `lockf()` system calls.

See also

[Format of Version 5 Babyl Files](https://quimby.gnus.org/notes/BABYL)
:   A specification of the Babyl format.

[Reading Mail with Rmail](https://www.gnu.org/software/emacs/manual/html_node/emacs/Rmail.html)
:   The Rmail manual, with some information on Babyl semantics.

### `MMDF` objects[Â¶](#mmdf-objects "Link to this heading")

*class* mailbox.MMDF(*path*, *factory=None*, *create=True*)[Â¶](#mailbox.MMDF "Link to this definition")
:   A subclass of [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") for mailboxes in MMDF format. Parameter *factory*
    is a callable object that accepts a file-like message representation (which
    behaves as if opened in binary mode) and returns a custom representation. If
    *factory* is `None`, [`MMDFMessage`](#mailbox.MMDFMessage "mailbox.MMDFMessage") is used as the default message
    representation. If *create* is `True`, the mailbox is created if it does not
    exist.

    MMDF is a single-file mailbox format invented for the Multichannel Memorandum
    Distribution Facility, a mail transfer agent. Each message is in the same
    form as an mbox message but is bracketed before and after by lines containing
    four Control-A (`'\001'`) characters. As with the mbox format, the
    beginning of each message is indicated by a line whose first five characters
    are âFrom â, but additional occurrences of âFrom â are not transformed to
    â>From â when storing messages because the extra message separator lines
    prevent mistaking such occurrences for the starts of subsequent messages.

    Some [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") methods implemented by `MMDF` deserve special
    remarks:

    get\_bytes(*key*, *from\_=False*)[Â¶](#mailbox.MMDF.get_bytes "Link to this definition")
    :   Note: This method has an extra parameter (*from\_*) compared with other classes.
        The first line of an mbox file entry is the Unix âFrom â line.
        If *from\_* is False, the first line of the file is dropped.

    get\_file(*key*, *from\_=False*)[Â¶](#mailbox.MMDF.get_file "Link to this definition")
    :   Using the file after calling [`flush()`](#mailbox.Mailbox.flush "mailbox.Mailbox.flush") or
        [`close()`](#mailbox.Mailbox.close "mailbox.Mailbox.close") on the `MMDF` instance may yield
        unpredictable results or raise an exception.

        Note: This method has an extra parameter (*from\_*) compared with other classes.
        The first line of an mbox file entry is the Unix âFrom â line.
        If *from\_* is False, the first line of the file is dropped.

    lock()[Â¶](#mailbox.MMDF.lock "Link to this definition")

    unlock()[Â¶](#mailbox.MMDF.unlock "Link to this definition")
    :   Three locking mechanisms are usedâdot locking and, if available, the
        `flock()` and `lockf()` system calls.

See also

[mmdf man page from tin](http://www.tin.org/bin/man.cgi?section=5&topic=mmdf)
:   A specification of MMDF format from the documentation of tin, a newsreader.

[MMDF](https://en.wikipedia.org/wiki/MMDF)
:   A Wikipedia article describing the Multichannel Memorandum Distribution
    Facility.

## `Message` objects[Â¶](#message-objects "Link to this heading")

*class* mailbox.Message(*message=None*)[Â¶](#mailbox.Message "Link to this definition")
:   A subclass of the [`email.message`](email.message.html#module-email.message "email.message: The base class representing email messages.") moduleâs
    [`Message`](email.compat32-message.html#email.message.Message "email.message.Message"). Subclasses of `mailbox.Message` add
    mailbox-format-specific state and behavior.

    If *message* is omitted, the new instance is created in a default, empty state.
    If *message* is an [`email.message.Message`](email.compat32-message.html#email.message.Message "email.message.Message") instance, its contents are
    copied; furthermore, any format-specific information is converted insofar as
    possible if *message* is a `Message` instance. If *message* is a string,
    a byte string,
    or a file, it should contain an [**RFC 5322**](https://datatracker.ietf.org/doc/html/rfc5322.html)-compliant message, which is read
    and parsed. Files should be open in binary mode, but text mode files
    are accepted for backward compatibility.

    The format-specific state and behaviors offered by subclasses vary, but in
    general it is only the properties that are not specific to a particular
    mailbox that are supported (although presumably the properties are specific
    to a particular mailbox format). For example, file offsets for single-file
    mailbox formats and file names for directory-based mailbox formats are not
    retained, because they are only applicable to the original mailbox. But state
    such as whether a message has been read by the user or marked as important is
    retained, because it applies to the message itself.

    There is no requirement that `Message` instances be used to represent
    messages retrieved using [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") instances. In some situations, the
    time and memory required to generate `Message` representations might
    not be acceptable. For such situations, `Mailbox` instances also
    offer string and file-like representations, and a custom message factory may
    be specified when a `Mailbox` instance is initialized.

### `MaildirMessage` objects[Â¶](#maildirmessage-objects "Link to this heading")

*class* mailbox.MaildirMessage(*message=None*)[Â¶](#mailbox.MaildirMessage "Link to this definition")
:   A message with Maildir-specific behaviors. Parameter *message* has the same
    meaning as with the [`Message`](#mailbox.Message "mailbox.Message") constructor.

    Typically, a mail user agent application moves all of the messages in the
    `new` subdirectory to the `cur` subdirectory after the first time
    the user opens and closes the mailbox, recording that the messages are old
    whether or not theyâve actually been read. Each message in `cur` has an
    âinfoâ section added to its file name to store information about its state.
    (Some mail readers may also add an âinfoâ section to messages in
    `new`.) The âinfoâ section may take one of two forms: it may contain
    â2,â followed by a list of standardized flags (e.g., â2,FRâ) or it may
    contain â1,â followed by so-called experimental information. Standard flags
    for Maildir messages are as follows:

    | Flag | Meaning | Explanation |
    | --- | --- | --- |
    | D | Draft | Under composition |
    | F | Flagged | Marked as important |
    | P | Passed | Forwarded, resent, or bounced |
    | R | Replied | Replied to |
    | S | Seen | Read |
    | T | Trashed | Marked for subsequent deletion |

    `MaildirMessage` instances offer the following methods:

    get\_subdir()[Â¶](#mailbox.MaildirMessage.get_subdir "Link to this definition")
    :   Return either ânewâ (if the message should be stored in the `new`
        subdirectory) or âcurâ (if the message should be stored in the `cur`
        subdirectory).

        Note

        A message is typically moved from `new` to `cur` after its
        mailbox has been accessed, whether or not the message has been
        read. A message `msg` has been read if `"S" in msg.get_flags()` is
        `True`.

    set\_subdir(*subdir*)[Â¶](#mailbox.MaildirMessage.set_subdir "Link to this definition")
    :   Set the subdirectory the message should be stored in. Parameter *subdir*
        must be either ânewâ or âcurâ.

    get\_flags()[Â¶](#mailbox.MaildirMessage.get_flags "Link to this definition")
    :   Return a string specifying the flags that are currently set. If the
        message complies with the standard Maildir format, the result is the
        concatenation in alphabetical order of zero or one occurrence of each of
        `'D'`, `'F'`, `'P'`, `'R'`, `'S'`, and `'T'`. The empty string
        is returned if no flags are set or if âinfoâ contains experimental
        semantics.

    set\_flags(*flags*)[Â¶](#mailbox.MaildirMessage.set_flags "Link to this definition")
    :   Set the flags specified by *flags* and unset all others.

    add\_flag(*flag*)[Â¶](#mailbox.MaildirMessage.add_flag "Link to this definition")
    :   Set the flag(s) specified by *flag* without changing other flags. To add
        more than one flag at a time, *flag* may be a string of more than one
        character. The current âinfoâ is overwritten whether or not it contains
        experimental information rather than flags.

    remove\_flag(*flag*)[Â¶](#mailbox.MaildirMessage.remove_flag "Link to this definition")
    :   Unset the flag(s) specified by *flag* without changing other flags. To
        remove more than one flag at a time, *flag* may be a string of more than
        one character. If âinfoâ contains experimental information rather than
        flags, the current âinfoâ is not modified.

    get\_date()[Â¶](#mailbox.MaildirMessage.get_date "Link to this definition")
    :   Return the delivery date of the message as a floating-point number
        representing seconds since the epoch.

    set\_date(*date*)[Â¶](#mailbox.MaildirMessage.set_date "Link to this definition")
    :   Set the delivery date of the message to *date*, a floating-point number
        representing seconds since the epoch.

    get\_info()[Â¶](#mailbox.MaildirMessage.get_info "Link to this definition")
    :   Return a string containing the âinfoâ for a message. This is useful for
        accessing and modifying âinfoâ that is experimental (i.e., not a list of
        flags).

    set\_info(*info*)[Â¶](#mailbox.MaildirMessage.set_info "Link to this definition")
    :   Set âinfoâ to *info*, which should be a string.

When a `MaildirMessage` instance is created based upon an
[`mboxMessage`](#mailbox.mboxMessage "mailbox.mboxMessage") or [`MMDFMessage`](#mailbox.MMDFMessage "mailbox.MMDFMessage") instance, the *Status*
and *X-Status* headers are omitted and the following conversions
take place:

| Resulting state | [`mboxMessage`](#mailbox.mboxMessage "mailbox.mboxMessage") or [`MMDFMessage`](#mailbox.MMDFMessage "mailbox.MMDFMessage") state |
| --- | --- |
| âcurâ subdirectory | O flag |
| F flag | F flag |
| R flag | A flag |
| S flag | R flag |
| T flag | D flag |

When a `MaildirMessage` instance is created based upon an
[`MHMessage`](#mailbox.MHMessage "mailbox.MHMessage") instance, the following conversions take place:

| Resulting state | [`MHMessage`](#mailbox.MHMessage "mailbox.MHMessage") state |
| --- | --- |
| âcurâ subdirectory | âunseenâ sequence |
| âcurâ subdirectory and S flag | no âunseenâ sequence |
| F flag | âflaggedâ sequence |
| R flag | ârepliedâ sequence |

When a `MaildirMessage` instance is created based upon a
[`BabylMessage`](#mailbox.BabylMessage "mailbox.BabylMessage") instance, the following conversions take place:

| Resulting state | [`BabylMessage`](#mailbox.BabylMessage "mailbox.BabylMessage") state |
| --- | --- |
| âcurâ subdirectory | âunseenâ label |
| âcurâ subdirectory and S flag | no âunseenâ label |
| P flag | âforwardedâ or âresentâ label |
| R flag | âansweredâ label |
| T flag | âdeletedâ label |

### `mboxMessage` objects[Â¶](#mboxmessage-objects "Link to this heading")

*class* mailbox.mboxMessage(*message=None*)[Â¶](#mailbox.mboxMessage "Link to this definition")
:   A message with mbox-specific behaviors. Parameter *message* has the same meaning
    as with the [`Message`](#mailbox.Message "mailbox.Message") constructor.

    Messages in an mbox mailbox are stored together in a single file. The
    senderâs envelope address and the time of delivery are typically stored in a
    line beginning with âFrom â that is used to indicate the start of a message,
    though there is considerable variation in the exact format of this data among
    mbox implementations. Flags that indicate the state of the message, such as
    whether it has been read or marked as important, are typically stored in
    *Status* and *X-Status* headers.

    Conventional flags for mbox messages are as follows:

    | Flag | Meaning | Explanation |
    | --- | --- | --- |
    | R | Read | Read |
    | O | Old | Previously detected by MUA |
    | D | Deleted | Marked for subsequent deletion |
    | F | Flagged | Marked as important |
    | A | Answered | Replied to |

    The âRâ and âOâ flags are stored in the *Status* header, and the
    âDâ, âFâ, and âAâ flags are stored in the *X-Status* header. The
    flags and headers typically appear in the order mentioned.

    `mboxMessage` instances offer the following methods:

    get\_from()[Â¶](#mailbox.mboxMessage.get_from "Link to this definition")
    :   Return a string representing the âFrom â line that marks the start of the
        message in an mbox mailbox. The leading âFrom â and the trailing newline
        are excluded.

    set\_from(*from\_*, *time\_=None*)[Â¶](#mailbox.mboxMessage.set_from "Link to this definition")
    :   Set the âFrom â line to *from\_*, which should be specified without a
        leading âFrom â or trailing newline. For convenience, *time\_* may be
        specified and will be formatted appropriately and appended to *from\_*. If
        *time\_* is specified, it should be a [`time.struct_time`](time.html#time.struct_time "time.struct_time") instance, a
        tuple suitable for passing to [`time.strftime()`](time.html#time.strftime "time.strftime"), or `True` (to use
        [`time.gmtime()`](time.html#time.gmtime "time.gmtime")).

    get\_flags()[Â¶](#mailbox.mboxMessage.get_flags "Link to this definition")
    :   Return a string specifying the flags that are currently set. If the
        message complies with the conventional format, the result is the
        concatenation in the following order of zero or one occurrence of each of
        `'R'`, `'O'`, `'D'`, `'F'`, and `'A'`.

    set\_flags(*flags*)[Â¶](#mailbox.mboxMessage.set_flags "Link to this definition")
    :   Set the flags specified by *flags* and unset all others. Parameter *flags*
        should be the concatenation in any order of zero or more occurrences of
        each of `'R'`, `'O'`, `'D'`, `'F'`, and `'A'`.

    add\_flag(*flag*)[Â¶](#mailbox.mboxMessage.add_flag "Link to this definition")
    :   Set the flag(s) specified by *flag* without changing other flags. To add
        more than one flag at a time, *flag* may be a string of more than one
        character.

    remove\_flag(*flag*)[Â¶](#mailbox.mboxMessage.remove_flag "Link to this definition")
    :   Unset the flag(s) specified by *flag* without changing other flags. To
        remove more than one flag at a time, *flag* may be a string of more than
        one character.

When an `mboxMessage` instance is created based upon a
[`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") instance, a âFrom â line is generated based upon the
`MaildirMessage` instanceâs delivery date, and the following conversions
take place:

| Resulting state | [`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") state |
| --- | --- |
| R flag | S flag |
| O flag | âcurâ subdirectory |
| D flag | T flag |
| F flag | F flag |
| A flag | R flag |

When an `mboxMessage` instance is created based upon an
[`MHMessage`](#mailbox.MHMessage "mailbox.MHMessage") instance, the following conversions take place:

| Resulting state | [`MHMessage`](#mailbox.MHMessage "mailbox.MHMessage") state |
| --- | --- |
| R flag and O flag | no âunseenâ sequence |
| O flag | âunseenâ sequence |
| F flag | âflaggedâ sequence |
| A flag | ârepliedâ sequence |

When an `mboxMessage` instance is created based upon a
[`BabylMessage`](#mailbox.BabylMessage "mailbox.BabylMessage") instance, the following conversions take place:

| Resulting state | [`BabylMessage`](#mailbox.BabylMessage "mailbox.BabylMessage") state |
| --- | --- |
| R flag and O flag | no âunseenâ label |
| O flag | âunseenâ label |
| D flag | âdeletedâ label |
| A flag | âansweredâ label |

When a `mboxMessage` instance is created based upon an
[`MMDFMessage`](#mailbox.MMDFMessage "mailbox.MMDFMessage")
instance, the âFrom â line is copied and all flags directly correspond:

| Resulting state | [`MMDFMessage`](#mailbox.MMDFMessage "mailbox.MMDFMessage") state |
| --- | --- |
| R flag | R flag |
| O flag | O flag |
| D flag | D flag |
| F flag | F flag |
| A flag | A flag |

### `MHMessage` objects[Â¶](#mhmessage-objects "Link to this heading")

*class* mailbox.MHMessage(*message=None*)[Â¶](#mailbox.MHMessage "Link to this definition")
:   A message with MH-specific behaviors. Parameter *message* has the same meaning
    as with the [`Message`](#mailbox.Message "mailbox.Message") constructor.

    MH messages do not support marks or flags in the traditional sense, but they
    do support sequences, which are logical groupings of arbitrary messages. Some
    mail reading programs (although not the standard **mh** and
    **nmh**) use sequences in much the same way flags are used with other
    formats, as follows:

    | Sequence | Explanation |
    | --- | --- |
    | unseen | Not read, but previously detected by MUA |
    | replied | Replied to |
    | flagged | Marked as important |

    `MHMessage` instances offer the following methods:

    get\_sequences()[Â¶](#mailbox.MHMessage.get_sequences "Link to this definition")
    :   Return a list of the names of sequences that include this message.

    set\_sequences(*sequences*)[Â¶](#mailbox.MHMessage.set_sequences "Link to this definition")
    :   Set the list of sequences that include this message.

    add\_sequence(*sequence*)[Â¶](#mailbox.MHMessage.add_sequence "Link to this definition")
    :   Add *sequence* to the list of sequences that include this message.

    remove\_sequence(*sequence*)[Â¶](#mailbox.MHMessage.remove_sequence "Link to this definition")
    :   Remove *sequence* from the list of sequences that include this message.

When an `MHMessage` instance is created based upon a
[`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") instance, the following conversions take place:

| Resulting state | [`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") state |
| --- | --- |
| âunseenâ sequence | no S flag |
| ârepliedâ sequence | R flag |
| âflaggedâ sequence | F flag |

When an `MHMessage` instance is created based upon an
[`mboxMessage`](#mailbox.mboxMessage "mailbox.mboxMessage") or [`MMDFMessage`](#mailbox.MMDFMessage "mailbox.MMDFMessage") instance, the *Status*
and *X-Status* headers are omitted and the following conversions
take place:

| Resulting state | [`mboxMessage`](#mailbox.mboxMessage "mailbox.mboxMessage") or [`MMDFMessage`](#mailbox.MMDFMessage "mailbox.MMDFMessage") state |
| --- | --- |
| âunseenâ sequence | no R flag |
| ârepliedâ sequence | A flag |
| âflaggedâ sequence | F flag |

When an `MHMessage` instance is created based upon a
[`BabylMessage`](#mailbox.BabylMessage "mailbox.BabylMessage") instance, the following conversions take place:

| Resulting state | [`BabylMessage`](#mailbox.BabylMessage "mailbox.BabylMessage") state |
| --- | --- |
| âunseenâ sequence | âunseenâ label |
| ârepliedâ sequence | âansweredâ label |

### `BabylMessage` objects[Â¶](#babylmessage-objects "Link to this heading")

*class* mailbox.BabylMessage(*message=None*)[Â¶](#mailbox.BabylMessage "Link to this definition")
:   A message with Babyl-specific behaviors. Parameter *message* has the same
    meaning as with the [`Message`](#mailbox.Message "mailbox.Message") constructor.

    Certain message labels, called *attributes*, are defined by convention
    to have special meanings. The attributes are as follows:

    | Label | Explanation |
    | --- | --- |
    | unseen | Not read, but previously detected by MUA |
    | deleted | Marked for subsequent deletion |
    | filed | Copied to another file or mailbox |
    | answered | Replied to |
    | forwarded | Forwarded |
    | edited | Modified by the user |
    | resent | Resent |

    By default, Rmail displays only visible headers. The `BabylMessage`
    class, though, uses the original headers because they are more
    complete. Visible headers may be accessed explicitly if desired.

    `BabylMessage` instances offer the following methods:

    get\_labels()[Â¶](#mailbox.BabylMessage.get_labels "Link to this definition")
    :   Return a list of labels on the message.

    set\_labels(*labels*)[Â¶](#mailbox.BabylMessage.set_labels "Link to this definition")
    :   Set the list of labels on the message to *labels*.

    add\_label(*label*)[Â¶](#mailbox.BabylMessage.add_label "Link to this definition")
    :   Add *label* to the list of labels on the message.

    remove\_label(*label*)[Â¶](#mailbox.BabylMessage.remove_label "Link to this definition")
    :   Remove *label* from the list of labels on the message.

    get\_visible()[Â¶](#mailbox.BabylMessage.get_visible "Link to this definition")
    :   Return a [`Message`](#mailbox.Message "mailbox.Message") instance whose headers are the messageâs
        visible headers and whose body is empty.

    set\_visible(*visible*)[Â¶](#mailbox.BabylMessage.set_visible "Link to this definition")
    :   Set the messageâs visible headers to be the same as the headers in
        *message*. Parameter *visible* should be a [`Message`](#mailbox.Message "mailbox.Message") instance, an
        [`email.message.Message`](email.compat32-message.html#email.message.Message "email.message.Message") instance, a string, or a file-like object
        (which should be open in text mode).

    update\_visible()[Â¶](#mailbox.BabylMessage.update_visible "Link to this definition")
    :   When a `BabylMessage` instanceâs original headers are modified, the
        visible headers are not automatically modified to correspond. This method
        updates the visible headers as follows: each visible header with a
        corresponding original header is set to the value of the original header,
        each visible header without a corresponding original header is removed,
        and any of *Date*, *From*, *Reply-To*,
        *To*, *CC*, and *Subject* that are
        present in the original headers but not the visible headers are added to
        the visible headers.

When a `BabylMessage` instance is created based upon a
[`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") instance, the following conversions take place:

| Resulting state | [`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") state |
| --- | --- |
| âunseenâ label | no S flag |
| âdeletedâ label | T flag |
| âansweredâ label | R flag |
| âforwardedâ label | P flag |

When a `BabylMessage` instance is created based upon an
[`mboxMessage`](#mailbox.mboxMessage "mailbox.mboxMessage") or [`MMDFMessage`](#mailbox.MMDFMessage "mailbox.MMDFMessage") instance, the *Status*
and *X-Status* headers are omitted and the following conversions
take place:

| Resulting state | [`mboxMessage`](#mailbox.mboxMessage "mailbox.mboxMessage") or [`MMDFMessage`](#mailbox.MMDFMessage "mailbox.MMDFMessage") state |
| --- | --- |
| âunseenâ label | no R flag |
| âdeletedâ label | D flag |
| âansweredâ label | A flag |

When a `BabylMessage` instance is created based upon an
[`MHMessage`](#mailbox.MHMessage "mailbox.MHMessage") instance, the following conversions take place:

| Resulting state | [`MHMessage`](#mailbox.MHMessage "mailbox.MHMessage") state |
| --- | --- |
| âunseenâ label | âunseenâ sequence |
| âansweredâ label | ârepliedâ sequence |

### `MMDFMessage` objects[Â¶](#mmdfmessage-objects "Link to this heading")

*class* mailbox.MMDFMessage(*message=None*)[Â¶](#mailbox.MMDFMessage "Link to this definition")
:   A message with MMDF-specific behaviors. Parameter *message* has the same meaning
    as with the [`Message`](#mailbox.Message "mailbox.Message") constructor.

    As with message in an mbox mailbox, MMDF messages are stored with the
    senderâs address and the delivery date in an initial line beginning with
    âFrom â. Likewise, flags that indicate the state of the message are
    typically stored in *Status* and *X-Status* headers.

    Conventional flags for MMDF messages are identical to those of mbox message
    and are as follows:

    | Flag | Meaning | Explanation |
    | --- | --- | --- |
    | R | Read | Read |
    | O | Old | Previously detected by MUA |
    | D | Deleted | Marked for subsequent deletion |
    | F | Flagged | Marked as important |
    | A | Answered | Replied to |

    The âRâ and âOâ flags are stored in the *Status* header, and the
    âDâ, âFâ, and âAâ flags are stored in the *X-Status* header. The
    flags and headers typically appear in the order mentioned.

    `MMDFMessage` instances offer the following methods, which are
    identical to those offered by [`mboxMessage`](#mailbox.mboxMessage "mailbox.mboxMessage"):

    get\_from()[Â¶](#mailbox.MMDFMessage.get_from "Link to this definition")
    :   Return a string representing the âFrom â line that marks the start of the
        message in an mbox mailbox. The leading âFrom â and the trailing newline
        are excluded.

    set\_from(*from\_*, *time\_=None*)[Â¶](#mailbox.MMDFMessage.set_from "Link to this definition")
    :   Set the âFrom â line to *from\_*, which should be specified without a
        leading âFrom â or trailing newline. For convenience, *time\_* may be
        specified and will be formatted appropriately and appended to *from\_*. If
        *time\_* is specified, it should be a [`time.struct_time`](time.html#time.struct_time "time.struct_time") instance, a
        tuple suitable for passing to [`time.strftime()`](time.html#time.strftime "time.strftime"), or `True` (to use
        [`time.gmtime()`](time.html#time.gmtime "time.gmtime")).

    get\_flags()[Â¶](#mailbox.MMDFMessage.get_flags "Link to this definition")
    :   Return a string specifying the flags that are currently set. If the
        message complies with the conventional format, the result is the
        concatenation in the following order of zero or one occurrence of each of
        `'R'`, `'O'`, `'D'`, `'F'`, and `'A'`.

    set\_flags(*flags*)[Â¶](#mailbox.MMDFMessage.set_flags "Link to this definition")
    :   Set the flags specified by *flags* and unset all others. Parameter *flags*
        should be the concatenation in any order of zero or more occurrences of
        each of `'R'`, `'O'`, `'D'`, `'F'`, and `'A'`.

    add\_flag(*flag*)[Â¶](#mailbox.MMDFMessage.add_flag "Link to this definition")
    :   Set the flag(s) specified by *flag* without changing other flags. To add
        more than one flag at a time, *flag* may be a string of more than one
        character.

    remove\_flag(*flag*)[Â¶](#mailbox.MMDFMessage.remove_flag "Link to this definition")
    :   Unset the flag(s) specified by *flag* without changing other flags. To
        remove more than one flag at a time, *flag* may be a string of more than
        one character.

When an `MMDFMessage` instance is created based upon a
[`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") instance, a âFrom â line is generated based upon the
`MaildirMessage` instanceâs delivery date, and the following conversions
take place:

| Resulting state | [`MaildirMessage`](#mailbox.MaildirMessage "mailbox.MaildirMessage") state |
| --- | --- |
| R flag | S flag |
| O flag | âcurâ subdirectory |
| D flag | T flag |
| F flag | F flag |
| A flag | R flag |

When an `MMDFMessage` instance is created based upon an
[`MHMessage`](#mailbox.MHMessage "mailbox.MHMessage") instance, the following conversions take place:

| Resulting state | [`MHMessage`](#mailbox.MHMessage "mailbox.MHMessage") state |
| --- | --- |
| R flag and O flag | no âunseenâ sequence |
| O flag | âunseenâ sequence |
| F flag | âflaggedâ sequence |
| A flag | ârepliedâ sequence |

When an `MMDFMessage` instance is created based upon a
[`BabylMessage`](#mailbox.BabylMessage "mailbox.BabylMessage") instance, the following conversions take place:

| Resulting state | [`BabylMessage`](#mailbox.BabylMessage "mailbox.BabylMessage") state |
| --- | --- |
| R flag and O flag | no âunseenâ label |
| O flag | âunseenâ label |
| D flag | âdeletedâ label |
| A flag | âansweredâ label |

When an `MMDFMessage` instance is created based upon an
[`mboxMessage`](#mailbox.mboxMessage "mailbox.mboxMessage") instance, the âFrom â line is copied and all flags directly
correspond:

| Resulting state | [`mboxMessage`](#mailbox.mboxMessage "mailbox.mboxMessage") state |
| --- | --- |
| R flag | R flag |
| O flag | O flag |
| D flag | D flag |
| F flag | F flag |
| A flag | A flag |

## Exceptions[Â¶](#exceptions "Link to this heading")

The following exception classes are defined in the `mailbox` module:

*exception* mailbox.Error[Â¶](#mailbox.Error "Link to this definition")
:   The base class for all other module-specific exceptions.

*exception* mailbox.NoSuchMailboxError[Â¶](#mailbox.NoSuchMailboxError "Link to this definition")
:   Raised when a mailbox is expected but is not found, such as when instantiating a
    [`Mailbox`](#mailbox.Mailbox "mailbox.Mailbox") subclass with a path that does not exist (and with the *create*
    parameter set to `False`), or when opening a folder that does not exist.

*exception* mailbox.NotEmptyError[Â¶](#mailbox.NotEmptyError "Link to this definition")
:   Raised when a mailbox is not empty but is expected to be, such as when deleting
    a folder that contains messages.

*exception* mailbox.ExternalClashError[Â¶](#mailbox.ExternalClashError "Link to this definition")
:   Raised when some mailbox-related condition beyond the control of the program
    causes it to be unable to proceed, such as when failing to acquire a lock that
    another program already holds, or when a uniquely generated file name
    already exists.

*exception* mailbox.FormatError[Â¶](#mailbox.FormatError "Link to this definition")
:   Raised when the data in a file cannot be parsed, such as when an [`MH`](#mailbox.MH "mailbox.MH")
    instance attempts to read a corrupted `.mh_sequences` file.

## Examples[Â¶](#examples "Link to this heading")

A simple example of printing the subjects of all messages in a mailbox that seem
interesting:

```
import mailbox
for message in mailbox.mbox('~/mbox'):
    subject = message['subject']       # Could possibly be None.
    if subject and 'python' in subject.lower():
        print(subject)
```

To copy all mail from a Babyl mailbox to an MH mailbox, converting all of the
format-specific information that can be converted:

```
import mailbox
destination = mailbox.MH('~/Mail')
destination.lock()
for message in mailbox.Babyl('~/RMAIL'):
    destination.add(mailbox.MHMessage(message))
destination.flush()
destination.unlock()
```

This example sorts mail from several mailing lists into different mailboxes,
being careful to avoid mail corruption due to concurrent modification by other
programs, mail loss due to interruption of the program, or premature termination
due to malformed messages in the mailbox:

```
import mailbox
import email.errors

list_names = ('python-list', 'python-dev', 'python-bugs')

boxes = {name: mailbox.mbox('~/email/%s' % name) for name in list_names}
inbox = mailbox.Maildir('~/Maildir', factory=None)

for key in inbox.iterkeys():
    try:
        message = inbox[key]
    except email.errors.MessageParseError:
        continue                # The message is malformed. Just leave it.

    for name in list_names:
        list_id = message['list-id']
        if list_id and name in list_id:
            # Get mailbox to use
            box = boxes[name]

            # Write copy to disk before removing original.
            # If there's a crash, you might duplicate a message, but
            # that's better than losing a message completely.
            box.lock()
            box.add(message)
            box.flush()
            box.unlock()

            # Remove original message
            inbox.lock()
            inbox.discard(key)
            inbox.flush()
            inbox.unlock()
            break               # Found destination, so stop looking.

for box in boxes.itervalues():
    box.close()
```
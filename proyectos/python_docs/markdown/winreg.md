# `winreg` â Windows registry access[Â¶](#module-winreg "Link to this heading")

---

These functions expose the Windows registry API to Python. Instead of using an
integer as the registry handle, a [handle object](#handle-object) is used
to ensure that the handles are closed correctly, even if the programmer neglects
to explicitly close them.

[Availability](intro.html#availability): Windows.

Changed in version 3.3: Several functions in this module used to raise a
[`WindowsError`](exceptions.html#WindowsError "WindowsError"), which is now an alias of [`OSError`](exceptions.html#OSError "OSError").

## Functions[Â¶](#functions "Link to this heading")

This module offers the following functions:

winreg.CloseKey(*hkey*)[Â¶](#winreg.CloseKey "Link to this definition")
:   Closes a previously opened registry key. The *hkey* argument specifies a
    previously opened key.

    Note

    If *hkey* is not closed using this method (or via [`hkey.Close()`](#winreg.PyHKEY.Close "winreg.PyHKEY.Close")), it is closed when the *hkey* object is destroyed by
    Python.

winreg.ConnectRegistry(*computer\_name*, *key*)[Â¶](#winreg.ConnectRegistry "Link to this definition")
:   Establishes a connection to a predefined registry handle on another computer,
    and returns a [handle object](#handle-object).

    *computer\_name* is the name of the remote computer, of the form
    `r"\\computername"`. If `None`, the local computer is used.

    *key* is the predefined handle to connect to.

    The return value is the handle of the opened key. If the function fails, an
    [`OSError`](exceptions.html#OSError "OSError") exception is raised.

    Raises an [auditing event](sys.html#auditing) `winreg.ConnectRegistry` with arguments `computer_name`, `key`.

    Changed in version 3.3: See [above](#exception-changed).

winreg.CreateKey(*key*, *sub\_key*)[Â¶](#winreg.CreateKey "Link to this definition")
:   Creates or opens the specified key, returning a
    [handle object](#handle-object).

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *sub\_key* is a string that names the key this method opens or creates.

    If *key* is one of the predefined keys, *sub\_key* may be `None`. In that
    case, the handle returned is the same key handle passed in to the function.

    If the key already exists, this function opens the existing key.

    The return value is the handle of the opened key. If the function fails, an
    [`OSError`](exceptions.html#OSError "OSError") exception is raised.

    Raises an [auditing event](sys.html#auditing) `winreg.CreateKey` with arguments `key`, `sub_key`, `access`.

    Raises an [auditing event](sys.html#auditing) `winreg.OpenKey/result` with argument `key`.

    Changed in version 3.3: See [above](#exception-changed).

winreg.CreateKeyEx(*key*, *sub\_key*, *reserved=0*, *access=KEY\_WRITE*)[Â¶](#winreg.CreateKeyEx "Link to this definition")
:   Creates or opens the specified key, returning a
    [handle object](#handle-object).

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *sub\_key* is a string that names the key this method opens or creates.

    *reserved* is a reserved integer, and must be zero. The default is zero.

    *access* is an integer that specifies an access mask that describes the desired
    security access for the key. Default is [`KEY_WRITE`](#winreg.KEY_WRITE "winreg.KEY_WRITE"). See
    [Access Rights](#access-rights) for other allowed values.

    If *key* is one of the predefined keys, *sub\_key* may be `None`. In that
    case, the handle returned is the same key handle passed in to the function.

    If the key already exists, this function opens the existing key.

    The return value is the handle of the opened key. If the function fails, an
    [`OSError`](exceptions.html#OSError "OSError") exception is raised.

    Raises an [auditing event](sys.html#auditing) `winreg.CreateKey` with arguments `key`, `sub_key`, `access`.

    Raises an [auditing event](sys.html#auditing) `winreg.OpenKey/result` with argument `key`.

    Added in version 3.2.

    Changed in version 3.3: See [above](#exception-changed).

winreg.DeleteKey(*key*, *sub\_key*)[Â¶](#winreg.DeleteKey "Link to this definition")
:   Deletes the specified key.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *sub\_key* is a string that must be a subkey of the key identified by the *key*
    parameter. This value must not be `None`, and the key may not have subkeys.

    *This method can not delete keys with subkeys.*

    If the method succeeds, the entire key, including all of its values, is removed.
    If the method fails, an [`OSError`](exceptions.html#OSError "OSError") exception is raised.

    Raises an [auditing event](sys.html#auditing) `winreg.DeleteKey` with arguments `key`, `sub_key`, `access`.

    Changed in version 3.3: See [above](#exception-changed).

winreg.DeleteKeyEx(*key*, *sub\_key*, *access=KEY\_WOW64\_64KEY*, *reserved=0*)[Â¶](#winreg.DeleteKeyEx "Link to this definition")
:   Deletes the specified key.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *sub\_key* is a string that must be a subkey of the key identified by the
    *key* parameter. This value must not be `None`, and the key may not have
    subkeys.

    *reserved* is a reserved integer, and must be zero. The default is zero.

    *access* is an integer that specifies an access mask that describes the
    desired security access for the key. Default is [`KEY_WOW64_64KEY`](#winreg.KEY_WOW64_64KEY "winreg.KEY_WOW64_64KEY").
    On 32-bit Windows, the WOW64 constants are ignored.
    See [Access Rights](#access-rights) for other allowed values.

    *This method can not delete keys with subkeys.*

    If the method succeeds, the entire key, including all of its values, is
    removed. If the method fails, an [`OSError`](exceptions.html#OSError "OSError") exception is raised.

    On unsupported Windows versions, [`NotImplementedError`](exceptions.html#NotImplementedError "NotImplementedError") is raised.

    Raises an [auditing event](sys.html#auditing) `winreg.DeleteKey` with arguments `key`, `sub_key`, `access`.

    Added in version 3.2.

    Changed in version 3.3: See [above](#exception-changed).

winreg.DeleteValue(*key*, *value*)[Â¶](#winreg.DeleteValue "Link to this definition")
:   Removes a named value from a registry key.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *value* is a string that identifies the value to remove.

    Raises an [auditing event](sys.html#auditing) `winreg.DeleteValue` with arguments `key`, `value`.

winreg.EnumKey(*key*, *index*)[Â¶](#winreg.EnumKey "Link to this definition")
:   Enumerates subkeys of an open registry key, returning a string.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *index* is an integer that identifies the index of the key to retrieve.

    The function retrieves the name of one subkey each time it is called. It is
    typically called repeatedly until an [`OSError`](exceptions.html#OSError "OSError") exception is
    raised, indicating, no more values are available.

    Raises an [auditing event](sys.html#auditing) `winreg.EnumKey` with arguments `key`, `index`.

    Changed in version 3.3: See [above](#exception-changed).

winreg.EnumValue(*key*, *index*)[Â¶](#winreg.EnumValue "Link to this definition")
:   Enumerates values of an open registry key, returning a tuple.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *index* is an integer that identifies the index of the value to retrieve.

    The function retrieves the name of one subkey each time it is called. It is
    typically called repeatedly, until an [`OSError`](exceptions.html#OSError "OSError") exception is
    raised, indicating no more values.

    The result is a tuple of 3 items:

    | Index | Meaning |
    | --- | --- |
    | `0` | A string that identifies the value name |
    | `1` | An object that holds the value data, and whose type depends on the underlying registry type |
    | `2` | An integer that identifies the type of the value data (see table in docs for [`SetValueEx()`](#winreg.SetValueEx "winreg.SetValueEx")) |

    Raises an [auditing event](sys.html#auditing) `winreg.EnumValue` with arguments `key`, `index`.

    Changed in version 3.3: See [above](#exception-changed).

winreg.ExpandEnvironmentStrings(*str*)[Â¶](#winreg.ExpandEnvironmentStrings "Link to this definition")
:   Expands environment variable placeholders `%NAME%` in strings like
    [`REG_EXPAND_SZ`](#winreg.REG_EXPAND_SZ "winreg.REG_EXPAND_SZ"):

    ```
    >>> ExpandEnvironmentStrings('%windir%')
    'C:\\Windows'
    ```

    Raises an [auditing event](sys.html#auditing) `winreg.ExpandEnvironmentStrings` with argument `str`.

winreg.FlushKey(*key*)[Â¶](#winreg.FlushKey "Link to this definition")
:   Writes all the attributes of a key to the registry.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    It is not necessary to call `FlushKey()` to change a key. Registry changes are
    flushed to disk by the registry using its lazy flusher. Registry changes are
    also flushed to disk at system shutdown. Unlike [`CloseKey()`](#winreg.CloseKey "winreg.CloseKey"), the
    `FlushKey()` method returns only when all the data has been written to the
    registry. An application should only call `FlushKey()` if it requires
    absolute certainty that registry changes are on disk.

    Note

    If you donât know whether a `FlushKey()` call is required, it probably
    isnât.

winreg.LoadKey(*key*, *sub\_key*, *file\_name*)[Â¶](#winreg.LoadKey "Link to this definition")
:   Creates a subkey under the specified key and stores registration information
    from a specified file into that subkey.

    *key* is a handle returned by [`ConnectRegistry()`](#winreg.ConnectRegistry "winreg.ConnectRegistry") or one of the constants
    [`HKEY_USERS`](#winreg.HKEY_USERS "winreg.HKEY_USERS") or [`HKEY_LOCAL_MACHINE`](#winreg.HKEY_LOCAL_MACHINE "winreg.HKEY_LOCAL_MACHINE").

    *sub\_key* is a string that identifies the subkey to load.

    *file\_name* is the name of the file to load registry data from. This file must
    have been created with the [`SaveKey()`](#winreg.SaveKey "winreg.SaveKey") function. Under the file allocation
    table (FAT) file system, the filename may not have an extension.

    A call to `LoadKey()` fails if the calling process does not have the
    `SE_RESTORE_PRIVILEGE` privilege. Note that privileges are different
    from permissions â see the [RegLoadKey documentation](https://msdn.microsoft.com/en-us/library/ms724889%28v=VS.85%29.aspx) for
    more details.

    If *key* is a handle returned by [`ConnectRegistry()`](#winreg.ConnectRegistry "winreg.ConnectRegistry"), then the path
    specified in *file\_name* is relative to the remote computer.

    Raises an [auditing event](sys.html#auditing) `winreg.LoadKey` with arguments `key`, `sub_key`, `file_name`.

winreg.OpenKey(*key*, *sub\_key*, *reserved=0*, *access=KEY\_READ*)[Â¶](#winreg.OpenKey "Link to this definition")

winreg.OpenKeyEx(*key*, *sub\_key*, *reserved=0*, *access=KEY\_READ*)[Â¶](#winreg.OpenKeyEx "Link to this definition")
:   Opens the specified key, returning a [handle object](#handle-object).

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *sub\_key* is a string that identifies the sub\_key to open.

    *reserved* is a reserved integer, and must be zero. The default is zero.

    *access* is an integer that specifies an access mask that describes the desired
    security access for the key. Default is [`KEY_READ`](#winreg.KEY_READ "winreg.KEY_READ"). See [Access
    Rights](#access-rights) for other allowed values.

    The result is a new handle to the specified key.

    If the function fails, [`OSError`](exceptions.html#OSError "OSError") is raised.

    Raises an [auditing event](sys.html#auditing) `winreg.OpenKey` with arguments `key`, `sub_key`, `access`.

    Raises an [auditing event](sys.html#auditing) `winreg.OpenKey/result` with argument `key`.

    Changed in version 3.2: Allow the use of named arguments.

    Changed in version 3.3: See [above](#exception-changed).

winreg.QueryInfoKey(*key*)[Â¶](#winreg.QueryInfoKey "Link to this definition")
:   Returns information about a key, as a tuple.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    The result is a tuple of 3 items:

    | Index | Meaning |
    | --- | --- |
    | `0` | An integer giving the number of sub keys this key has. |
    | `1` | An integer giving the number of values this key has. |
    | `2` | An integer giving when the key was last modified (if available) as 100âs of nanoseconds since Jan 1, 1601. |

    Raises an [auditing event](sys.html#auditing) `winreg.QueryInfoKey` with argument `key`.

winreg.QueryValue(*key*, *sub\_key*)[Â¶](#winreg.QueryValue "Link to this definition")
:   Retrieves the unnamed value for a key, as a string.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *sub\_key* is a string that holds the name of the subkey with which the value is
    associated. If this parameter is `None` or empty, the function retrieves the
    value set by the [`SetValue()`](#winreg.SetValue "winreg.SetValue") method for the key identified by *key*.

    Values in the registry have name, type, and data components. This method
    retrieves the data for a keyâs first value that has a `NULL` name. But the
    underlying API call doesnât return the type, so always use
    [`QueryValueEx()`](#winreg.QueryValueEx "winreg.QueryValueEx") if possible.

    Raises an [auditing event](sys.html#auditing) `winreg.QueryValue` with arguments `key`, `sub_key`, `value_name`.

winreg.QueryValueEx(*key*, *value\_name*)[Â¶](#winreg.QueryValueEx "Link to this definition")
:   Retrieves the type and data for a specified value name associated with
    an open registry key.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *value\_name* is a string indicating the value to query.

    The result is a tuple of 2 items:

    | Index | Meaning |
    | --- | --- |
    | `0` | The value of the registry item. |
    | `1` | An integer giving the registry type for this value (see table in docs for [`SetValueEx()`](#winreg.SetValueEx "winreg.SetValueEx")) |

    Raises an [auditing event](sys.html#auditing) `winreg.QueryValue` with arguments `key`, `sub_key`, `value_name`.

winreg.SaveKey(*key*, *file\_name*)[Â¶](#winreg.SaveKey "Link to this definition")
:   Saves the specified key, and all its subkeys to the specified file.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *file\_name* is the name of the file to save registry data to. This file
    cannot already exist. If this filename includes an extension, it cannot be
    used on file allocation table (FAT) file systems by the [`LoadKey()`](#winreg.LoadKey "winreg.LoadKey")
    method.

    If *key* represents a key on a remote computer, the path described by
    *file\_name* is relative to the remote computer. The caller of this method must
    possess the **SeBackupPrivilege** security privilege. Note that
    privileges are different than permissions â see the
    [Conflicts Between User Rights and Permissions documentation](https://msdn.microsoft.com/en-us/library/ms724878%28v=VS.85%29.aspx)
    for more details.

    This function passes `NULL` for *security\_attributes* to the API.

    Raises an [auditing event](sys.html#auditing) `winreg.SaveKey` with arguments `key`, `file_name`.

winreg.SetValue(*key*, *sub\_key*, *type*, *value*)[Â¶](#winreg.SetValue "Link to this definition")
:   Associates a value with a specified key.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *sub\_key* is a string that names the subkey with which the value is associated.

    *type* is an integer that specifies the type of the data. Currently this must be
    [`REG_SZ`](#winreg.REG_SZ "winreg.REG_SZ"), meaning only strings are supported. Use the [`SetValueEx()`](#winreg.SetValueEx "winreg.SetValueEx")
    function for support for other data types.

    *value* is a string that specifies the new value.

    If the key specified by the *sub\_key* parameter does not exist, the SetValue
    function creates it.

    Value lengths are limited by available memory. Long values (more than 2048
    bytes) should be stored as files with the filenames stored in the configuration
    registry. This helps the registry perform efficiently.

    The key identified by the *key* parameter must have been opened with
    [`KEY_SET_VALUE`](#winreg.KEY_SET_VALUE "winreg.KEY_SET_VALUE") access.

    Raises an [auditing event](sys.html#auditing) `winreg.SetValue` with arguments `key`, `sub_key`, `type`, `value`.

winreg.SetValueEx(*key*, *value\_name*, *reserved*, *type*, *value*)[Â¶](#winreg.SetValueEx "Link to this definition")
:   Stores data in the value field of an open registry key.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    *value\_name* is a string that names the subkey with which the value is
    associated.

    *reserved* can be anything â zero is always passed to the API.

    *type* is an integer that specifies the type of the data. See
    [Value Types](#value-types) for the available types.

    *value* is a string that specifies the new value.

    This method can also set additional value and type information for the specified
    key. The key identified by the key parameter must have been opened with
    [`KEY_SET_VALUE`](#winreg.KEY_SET_VALUE "winreg.KEY_SET_VALUE") access.

    To open the key, use the [`CreateKey()`](#winreg.CreateKey "winreg.CreateKey") or [`OpenKey()`](#winreg.OpenKey "winreg.OpenKey") methods.

    Value lengths are limited by available memory. Long values (more than 2048
    bytes) should be stored as files with the filenames stored in the configuration
    registry. This helps the registry perform efficiently.

    Raises an [auditing event](sys.html#auditing) `winreg.SetValue` with arguments `key`, `sub_key`, `type`, `value`.

winreg.DisableReflectionKey(*key*)[Â¶](#winreg.DisableReflectionKey "Link to this definition")
:   Disables registry reflection for 32-bit processes running on a 64-bit
    operating system.

    *key* is an already open key, or one of the predefined [HKEY\_\* constants](#hkey-constants).

    Will generally raise [`NotImplementedError`](exceptions.html#NotImplementedError "NotImplementedError") if executed on a 32-bit operating
    system.

    If the key is not on the reflection list, the function succeeds but has no
    effect. Disabling reflection for a key does not affect reflection of any
    subkeys.

    Raises an [auditing event](sys.html#auditing) `winreg.DisableReflectionKey` with argument `key`.

winreg.EnableReflectionKey(*key*)[Â¶](#winreg.EnableReflectionKey "Link to this definition")
:   Restores registry reflection for the specified disabled key.

    *key* is an already open key, or one of the predefined [HKEY\_\* constants](#hkey-constants).

    Will generally raise [`NotImplementedError`](exceptions.html#NotImplementedError "NotImplementedError") if executed on a 32-bit operating
    system.

    Restoring reflection for a key does not affect reflection of any subkeys.

    Raises an [auditing event](sys.html#auditing) `winreg.EnableReflectionKey` with argument `key`.

winreg.QueryReflectionKey(*key*)[Â¶](#winreg.QueryReflectionKey "Link to this definition")
:   Determines the reflection state for the specified key.

    *key* is an already open key, or one of the predefined
    [HKEY\_\* constants](#hkey-constants).

    Returns `True` if reflection is disabled.

    Will generally raise [`NotImplementedError`](exceptions.html#NotImplementedError "NotImplementedError") if executed on a 32-bit
    operating system.

    Raises an [auditing event](sys.html#auditing) `winreg.QueryReflectionKey` with argument `key`.

## Constants[Â¶](#constants "Link to this heading")

The following constants are defined for use in many `winreg` functions.

### HKEY\_\* Constants[Â¶](#hkey-constants "Link to this heading")

winreg.HKEY\_CLASSES\_ROOT[Â¶](#winreg.HKEY_CLASSES_ROOT "Link to this definition")
:   Registry entries subordinate to this key define types (or classes) of
    documents and the properties associated with those types. Shell and
    COM applications use the information stored under this key.

winreg.HKEY\_CURRENT\_USER[Â¶](#winreg.HKEY_CURRENT_USER "Link to this definition")
:   Registry entries subordinate to this key define the preferences of
    the current user. These preferences include the settings of
    environment variables, data about program groups, colors, printers,
    network connections, and application preferences.

winreg.HKEY\_LOCAL\_MACHINE[Â¶](#winreg.HKEY_LOCAL_MACHINE "Link to this definition")
:   Registry entries subordinate to this key define the physical state
    of the computer, including data about the bus type, system memory,
    and installed hardware and software.

winreg.HKEY\_USERS[Â¶](#winreg.HKEY_USERS "Link to this definition")
:   Registry entries subordinate to this key define the default user
    configuration for new users on the local computer and the user
    configuration for the current user.

winreg.HKEY\_PERFORMANCE\_DATA[Â¶](#winreg.HKEY_PERFORMANCE_DATA "Link to this definition")
:   Registry entries subordinate to this key allow you to access
    performance data. The data is not actually stored in the registry;
    the registry functions cause the system to collect the data from
    its source.

winreg.HKEY\_CURRENT\_CONFIG[Â¶](#winreg.HKEY_CURRENT_CONFIG "Link to this definition")
:   Contains information about the current hardware profile of the
    local computer system.

winreg.HKEY\_DYN\_DATA[Â¶](#winreg.HKEY_DYN_DATA "Link to this definition")
:   This key is not used in versions of Windows after 98.

### Access Rights[Â¶](#access-rights "Link to this heading")

For more information, see [Registry Key Security and Access](https://msdn.microsoft.com/en-us/library/ms724878%28v=VS.85%29.aspx).

winreg.KEY\_ALL\_ACCESS[Â¶](#winreg.KEY_ALL_ACCESS "Link to this definition")
:   Combines the STANDARD\_RIGHTS\_REQUIRED, [`KEY_QUERY_VALUE`](#winreg.KEY_QUERY_VALUE "winreg.KEY_QUERY_VALUE"),
    [`KEY_SET_VALUE`](#winreg.KEY_SET_VALUE "winreg.KEY_SET_VALUE"), [`KEY_CREATE_SUB_KEY`](#winreg.KEY_CREATE_SUB_KEY "winreg.KEY_CREATE_SUB_KEY"),
    [`KEY_ENUMERATE_SUB_KEYS`](#winreg.KEY_ENUMERATE_SUB_KEYS "winreg.KEY_ENUMERATE_SUB_KEYS"), [`KEY_NOTIFY`](#winreg.KEY_NOTIFY "winreg.KEY_NOTIFY"),
    and [`KEY_CREATE_LINK`](#winreg.KEY_CREATE_LINK "winreg.KEY_CREATE_LINK") access rights.

winreg.KEY\_WRITE[Â¶](#winreg.KEY_WRITE "Link to this definition")
:   Combines the STANDARD\_RIGHTS\_WRITE, [`KEY_SET_VALUE`](#winreg.KEY_SET_VALUE "winreg.KEY_SET_VALUE"), and
    [`KEY_CREATE_SUB_KEY`](#winreg.KEY_CREATE_SUB_KEY "winreg.KEY_CREATE_SUB_KEY") access rights.

winreg.KEY\_READ[Â¶](#winreg.KEY_READ "Link to this definition")
:   Combines the STANDARD\_RIGHTS\_READ, [`KEY_QUERY_VALUE`](#winreg.KEY_QUERY_VALUE "winreg.KEY_QUERY_VALUE"),
    [`KEY_ENUMERATE_SUB_KEYS`](#winreg.KEY_ENUMERATE_SUB_KEYS "winreg.KEY_ENUMERATE_SUB_KEYS"), and [`KEY_NOTIFY`](#winreg.KEY_NOTIFY "winreg.KEY_NOTIFY") values.

winreg.KEY\_EXECUTE[Â¶](#winreg.KEY_EXECUTE "Link to this definition")
:   Equivalent to [`KEY_READ`](#winreg.KEY_READ "winreg.KEY_READ").

winreg.KEY\_QUERY\_VALUE[Â¶](#winreg.KEY_QUERY_VALUE "Link to this definition")
:   Required to query the values of a registry key.

winreg.KEY\_SET\_VALUE[Â¶](#winreg.KEY_SET_VALUE "Link to this definition")
:   Required to create, delete, or set a registry value.

winreg.KEY\_CREATE\_SUB\_KEY[Â¶](#winreg.KEY_CREATE_SUB_KEY "Link to this definition")
:   Required to create a subkey of a registry key.

winreg.KEY\_ENUMERATE\_SUB\_KEYS[Â¶](#winreg.KEY_ENUMERATE_SUB_KEYS "Link to this definition")
:   Required to enumerate the subkeys of a registry key.

winreg.KEY\_NOTIFY[Â¶](#winreg.KEY_NOTIFY "Link to this definition")
:   Required to request change notifications for a registry key or for
    subkeys of a registry key.

winreg.KEY\_CREATE\_LINK[Â¶](#winreg.KEY_CREATE_LINK "Link to this definition")
:   Reserved for system use.

#### 64-bit Specific[Â¶](#bit-specific "Link to this heading")

For more information, see [Accessing an Alternate Registry View](https://msdn.microsoft.com/en-us/library/aa384129(v=VS.85).aspx).

winreg.KEY\_WOW64\_64KEY[Â¶](#winreg.KEY_WOW64_64KEY "Link to this definition")
:   Indicates that an application on 64-bit Windows should operate on
    the 64-bit registry view. On 32-bit Windows, this constant is ignored.

winreg.KEY\_WOW64\_32KEY[Â¶](#winreg.KEY_WOW64_32KEY "Link to this definition")
:   Indicates that an application on 64-bit Windows should operate on
    the 32-bit registry view. On 32-bit Windows, this constant is ignored.

### Value Types[Â¶](#value-types "Link to this heading")

For more information, see [Registry Value Types](https://msdn.microsoft.com/en-us/library/ms724884%28v=VS.85%29.aspx).

winreg.REG\_BINARY[Â¶](#winreg.REG_BINARY "Link to this definition")
:   Binary data in any form.

winreg.REG\_DWORD[Â¶](#winreg.REG_DWORD "Link to this definition")
:   32-bit number.

winreg.REG\_DWORD\_LITTLE\_ENDIAN[Â¶](#winreg.REG_DWORD_LITTLE_ENDIAN "Link to this definition")
:   A 32-bit number in little-endian format. Equivalent to [`REG_DWORD`](#winreg.REG_DWORD "winreg.REG_DWORD").

winreg.REG\_DWORD\_BIG\_ENDIAN[Â¶](#winreg.REG_DWORD_BIG_ENDIAN "Link to this definition")
:   A 32-bit number in big-endian format.

winreg.REG\_EXPAND\_SZ[Â¶](#winreg.REG_EXPAND_SZ "Link to this definition")
:   Null-terminated string containing references to environment
    variables (`%PATH%`).

winreg.REG\_LINK[Â¶](#winreg.REG_LINK "Link to this definition")
:   A Unicode symbolic link.

winreg.REG\_MULTI\_SZ[Â¶](#winreg.REG_MULTI_SZ "Link to this definition")
:   A sequence of null-terminated strings, terminated by two null characters.
    (Python handles this termination automatically.)

winreg.REG\_NONE[Â¶](#winreg.REG_NONE "Link to this definition")
:   No defined value type.

winreg.REG\_QWORD[Â¶](#winreg.REG_QWORD "Link to this definition")
:   A 64-bit number.

    Added in version 3.6.

winreg.REG\_QWORD\_LITTLE\_ENDIAN[Â¶](#winreg.REG_QWORD_LITTLE_ENDIAN "Link to this definition")
:   A 64-bit number in little-endian format. Equivalent to [`REG_QWORD`](#winreg.REG_QWORD "winreg.REG_QWORD").

    Added in version 3.6.

winreg.REG\_RESOURCE\_LIST[Â¶](#winreg.REG_RESOURCE_LIST "Link to this definition")
:   A device-driver resource list.

winreg.REG\_FULL\_RESOURCE\_DESCRIPTOR[Â¶](#winreg.REG_FULL_RESOURCE_DESCRIPTOR "Link to this definition")
:   A hardware setting.

winreg.REG\_RESOURCE\_REQUIREMENTS\_LIST[Â¶](#winreg.REG_RESOURCE_REQUIREMENTS_LIST "Link to this definition")
:   A hardware resource list.

winreg.REG\_SZ[Â¶](#winreg.REG_SZ "Link to this definition")
:   A null-terminated string.

## Registry Handle Objects[Â¶](#registry-handle-objects "Link to this heading")

This object wraps a Windows HKEY object, automatically closing it when the
object is destroyed. To guarantee cleanup, you can call either the
[`Close()`](#winreg.PyHKEY.Close "winreg.PyHKEY.Close") method on the object, or the [`CloseKey()`](#winreg.CloseKey "winreg.CloseKey") function.

All registry functions in this module return one of these objects.

All registry functions in this module which accept a handle object also accept
an integer, however, use of the handle object is encouraged.

Handle objects provide semantics for [`__bool__()`](../reference/datamodel.html#object.__bool__ "object.__bool__") â thus

```
if handle:
    print("Yes")
```

will print `Yes` if the handle is currently valid (has not been closed or
detached).

Handle objects can be converted to an integer (e.g., using the built-in
[`int()`](functions.html#int "int") function), in which case the underlying Windows handle value is
returned. You can also use the [`Detach()`](#winreg.PyHKEY.Detach "winreg.PyHKEY.Detach") method to return the
integer handle, and also disconnect the Windows handle from the handle object.

PyHKEY.Close()[Â¶](#winreg.PyHKEY.Close "Link to this definition")
:   Closes the underlying Windows handle.

    If the handle is already closed, no error is raised.

PyHKEY.Detach()[Â¶](#winreg.PyHKEY.Detach "Link to this definition")
:   Detaches the Windows handle from the handle object.

    The result is an integer that holds the value of the handle before it is
    detached. If the handle is already detached or closed, this will return
    zero.

    After calling this function, the handle is effectively invalidated, but the
    handle is not closed. You would call this function when you need the
    underlying Win32 handle to exist beyond the lifetime of the handle object.

    Raises an [auditing event](sys.html#auditing) `winreg.PyHKEY.Detach` with argument `key`.

PyHKEY.\_\_enter\_\_()[Â¶](#winreg.PyHKEY.__enter__ "Link to this definition")

PyHKEY.\_\_exit\_\_(*\*exc\_info*)[Â¶](#winreg.PyHKEY.__exit__ "Link to this definition")
:   The HKEY object implements [`__enter__()`](../reference/datamodel.html#object.__enter__ "object.__enter__") and
    [`__exit__()`](../reference/datamodel.html#object.__exit__ "object.__exit__") and thus supports the context protocol for the
    [`with`](../reference/compound_stmts.html#with) statement:

    ```
    with OpenKey(HKEY_LOCAL_MACHINE, "foo") as key:
        ...  # work with key
    ```

    will automatically close *key* when control leaves the [`with`](../reference/compound_stmts.html#with) block.
# Security Considerations[Â¶](#security-considerations "Link to this heading")

The following modules have specific security considerations:

* [`base64`](base64.html#module-base64 "base64: RFC 4648: Base16, Base32, Base64 Data Encodings; Base85 and Ascii85"): [base64 security considerations](base64.html#base64-security) in
  [**RFC 4648**](https://datatracker.ietf.org/doc/html/rfc4648.html)
* [`hashlib`](hashlib.html#module-hashlib "hashlib: Secure hash and message digest algorithms."): [all constructors take a âusedforsecurityâ keyword-only
  argument disabling known insecure and blocked algorithms](hashlib.html#hashlib-usedforsecurity)
* [`http.server`](http.server.html#module-http.server "http.server: HTTP server and request handlers.") is not suitable for production use, only implementing
  basic security checks. See the [security considerations](http.server.html#http-server-security).
* [`logging`](logging.html#module-logging "logging: Flexible event logging system for applications."): [Logging configuration uses eval()](logging.config.html#logging-eval-security)
* [`multiprocessing`](multiprocessing.html#module-multiprocessing "multiprocessing: Process-based parallelism."): [Connection.recv() uses pickle](multiprocessing.html#multiprocessing-recv-pickle-security)
* [`pickle`](pickle.html#module-pickle "pickle: Convert Python objects to streams of bytes and back."): [Restricting globals in pickle](pickle.html#pickle-restrict)
* [`random`](random.html#module-random "random: Generate pseudo-random numbers with various common distributions.") shouldnât be used for security purposes, use [`secrets`](secrets.html#module-secrets "secrets: Generate secure random numbers for managing secrets.")
  instead
* [`shelve`](shelve.html#module-shelve "shelve: Python object persistence."): [shelve is based on pickle and thus unsuitable for
  dealing with untrusted sources](shelve.html#shelve-security)
* [`ssl`](ssl.html#module-ssl "ssl: TLS/SSL wrapper for socket objects"): [SSL/TLS security considerations](ssl.html#ssl-security)
* [`subprocess`](subprocess.html#module-subprocess "subprocess: Subprocess management."): [Subprocess security considerations](subprocess.html#subprocess-security)
* [`tempfile`](tempfile.html#module-tempfile "tempfile: Generate temporary files and directories."): [mktemp is deprecated due to vulnerability to race
  conditions](tempfile.html#tempfile-mktemp-deprecated)
* [`xml`](xml.html#module-xml "xml: Package containing XML processing modules"): [XML security](xml.html#xml-security)
* [`zipfile`](zipfile.html#module-zipfile "zipfile: Read and write ZIP-format archive files."): [maliciously prepared .zip files can cause disk volume
  exhaustion](zipfile.html#zipfile-resources-limitations)

The [`-I`](../using/cmdline.html#cmdoption-I) command line option can be used to run Python in isolated
mode. When it cannot be used, the [`-P`](../using/cmdline.html#cmdoption-P) option or the
[`PYTHONSAFEPATH`](../using/cmdline.html#envvar-PYTHONSAFEPATH) environment variable can be used to not prepend a
potentially unsafe path to [`sys.path`](sys.html#sys.path "sys.path") such as the current directory, the
scriptâs directory or an empty string.
# `urllib.robotparser` â Parser for robots.txt[Â¶](#module-urllib.robotparser "Link to this heading")

**Source code:** [Lib/urllib/robotparser.py](https://github.com/python/cpython/tree/3.14/Lib/urllib/robotparser.py)

---

This module provides a single class, [`RobotFileParser`](#urllib.robotparser.RobotFileParser "urllib.robotparser.RobotFileParser"), which answers
questions about whether or not a particular user agent can fetch a URL on the
website that published the `robots.txt` file. For more details on the
structure of `robots.txt` files, see <http://www.robotstxt.org/orig.html>.

*class* urllib.robotparser.RobotFileParser(*url=''*)[Â¶](#urllib.robotparser.RobotFileParser "Link to this definition")
:   This class provides methods to read, parse and answer questions about the
    `robots.txt` file at *url*.

    set\_url(*url*)[Â¶](#urllib.robotparser.RobotFileParser.set_url "Link to this definition")
    :   Sets the URL referring to a `robots.txt` file.

    read()[Â¶](#urllib.robotparser.RobotFileParser.read "Link to this definition")
    :   Reads the `robots.txt` URL and feeds it to the parser.

    parse(*lines*)[Â¶](#urllib.robotparser.RobotFileParser.parse "Link to this definition")
    :   Parses the lines argument.

    can\_fetch(*useragent*, *url*)[Â¶](#urllib.robotparser.RobotFileParser.can_fetch "Link to this definition")
    :   Returns `True` if the *useragent* is allowed to fetch the *url*
        according to the rules contained in the parsed `robots.txt`
        file.

    mtime()[Â¶](#urllib.robotparser.RobotFileParser.mtime "Link to this definition")
    :   Returns the time the `robots.txt` file was last fetched. This is
        useful for long-running web spiders that need to check for new
        `robots.txt` files periodically.

    modified()[Â¶](#urllib.robotparser.RobotFileParser.modified "Link to this definition")
    :   Sets the time the `robots.txt` file was last fetched to the current
        time.

    crawl\_delay(*useragent*)[Â¶](#urllib.robotparser.RobotFileParser.crawl_delay "Link to this definition")
    :   Returns the value of the `Crawl-delay` parameter from `robots.txt`
        for the *useragent* in question. If there is no such parameter or it
        doesnât apply to the *useragent* specified or the `robots.txt` entry
        for this parameter has invalid syntax, return `None`.

        Added in version 3.6.

    request\_rate(*useragent*)[Â¶](#urllib.robotparser.RobotFileParser.request_rate "Link to this definition")
    :   Returns the contents of the `Request-rate` parameter from
        `robots.txt` as a [named tuple](../glossary.html#term-named-tuple) `RequestRate(requests, seconds)`.
        If there is no such parameter or it doesnât apply to the *useragent*
        specified or the `robots.txt` entry for this parameter has invalid
        syntax, return `None`.

        Added in version 3.6.

    site\_maps()[Â¶](#urllib.robotparser.RobotFileParser.site_maps "Link to this definition")
    :   Returns the contents of the `Sitemap` parameter from
        `robots.txt` in the form of a [`list()`](stdtypes.html#list "list"). If there is no such
        parameter or the `robots.txt` entry for this parameter has
        invalid syntax, return `None`.

        Added in version 3.8.

The following example demonstrates basic use of the [`RobotFileParser`](#urllib.robotparser.RobotFileParser "urllib.robotparser.RobotFileParser")
class:

```
>>> import urllib.robotparser
>>> rp = urllib.robotparser.RobotFileParser()
>>> rp.set_url("http://www.pythontest.net/robots.txt")
>>> rp.read()
>>> rrate = rp.request_rate("*")
>>> rrate.requests
1
>>> rrate.seconds
1
>>> rp.crawl_delay("*")
6
>>> rp.can_fetch("*", "http://www.pythontest.net/")
True
>>> rp.can_fetch("*", "http://www.pythontest.net/no-robots-here/")
False
```
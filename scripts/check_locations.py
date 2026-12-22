#!/usr/bin/env python3
"""
Lists all locations in conf/contributors.xml which have no coordinates in
conf/geocode.xml. Those contributors do not show up on the map.
See PUBLISHING.md for how to add them.

This only reports, it never fails. On GitHub, it shows up as warnings.
"""
import os
from os.path import abspath, dirname, join
from xml.dom.minidom import parse

CONF = join(dirname(dirname(abspath(__file__))), "conf")


def main():
    known = {loc.getAttribute("location")
             for loc in parse(join(CONF, "geocode.xml")).getElementsByTagName("loc")}
    missing = {}
    for c in parse(join(CONF, "contributors.xml")).getElementsByTagName("contributor"):
        location = c.getAttribute("location")
        if location and location not in known:
            missing.setdefault(location, []).append(c.getAttribute("name"))

    prefix = ""
    if os.environ.get("GITHUB_ACTIONS"):
        prefix = "::warning file=conf/geocode.xml,title=Missing coordinates::"
    for location, names in sorted(missing.items()):
        print(f'{prefix}No coordinates for "{location}" ({", ".join(names)}), '
              'please add them to conf/geocode.xml, see PUBLISHING.md')
    if not missing:
        print("All locations of contributors have coordinates.")


if __name__ == "__main__":
    main()

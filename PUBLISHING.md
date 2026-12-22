# Publishing

The website is published automatically, there is nothing to do by hand:

1. A push or merge to `master` starts the workflow
   [`.github/workflows/build.yml`](.github/workflows/build.yml).
2. It builds the website via `make`. Pull requests are only built, not published.
3. If that worked, `publish.sh` pushes the content of `www` to the `master` branch of
   [sagemath/sagemath.github.io](https://github.com/sagemath/sagemath.github.io).
4. GitHub Pages serves that repository as <https://www.sagemath.org>.

Never edit `sagemath.github.io` directly, the next run overwrites it.

The workflow also runs once a day. This picks up new entries in the
[publications](https://github.com/sagemath/publications) repository
and updates the list of working mirrors.
To publish right now, start it by hand: `gh workflow run build.yml -R sagemath/website`.
GitHub disables the daily run if there was no activity in this repository for 60 days.
It can be enabled again in the "Actions" tab.

## New contributors: add coordinates for the map

**This is the one step that needs a human or an agent.**

The [map of contributors](https://www.sagemath.org/development-map.html) needs coordinates
for each `location` in `conf/contributors.xml`. They are stored in `conf/geocode.xml`.
If they are missing, the website is still published, but the contributor is not on the map.
Contributors without a `location` don't need anything.

1. List the locations without coordinates (the workflow shows them as warnings, too):

       python3 scripts/check_locations.py

2. Look up latitude and longitude, e.g. at <https://www.openstreetmap.org>.
   The city or university is precise enough, please don't add home addresses.

3. Add a line to `conf/geocode.xml`, before `</locations>`:

       <loc location="Vienna, Austria" loclat="48.2082" loclng="16.3738"/>

   * `location` must be exactly the same text as in `conf/contributors.xml`.
   * `loclat` is north/south, `loclng` is east/west. South and west are negative.
   * One line per location, even if several contributors share it.

4. Run the check again and commit both files.

`scripts/geocode.py` can also look up locations via Google's Geocode API,
if there is an API key in `~/geocode.key`. The project has no such key right now.
Without it, the script only uses the coordinates in `conf/geocode.xml`.

## Access to sagemath.github.io

The workflow pushes with an SSH deploy key, which can only write to `sagemath/sagemath.github.io`:

* public key: deploy key "website publish workflow" of `sagemath/sagemath.github.io`
* private key: secret `PUBLISH_DEPLOY_KEY` in the environment `publish` of `sagemath/website`,
  which is only available to the `master` branch

To replace it, create a new pair with `ssh-keygen -t ed25519 -N "" -f key`,
update both places, and delete the local files.

## Publishing by hand

If the workflow is broken, `make publish` does the same from your own computer.
You need the Python dependencies (see [README.md](README.md)) and
SSH access with write permission to `sagemath/sagemath.github.io`.

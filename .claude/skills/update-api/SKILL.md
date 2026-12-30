---
name: update-api
description: Update the public API to a new version of django-istat-italian-places or to new ISTAT data, and check it online.
---

## 1. Change the version

Raise the minimum of `django-istat-italian-places` in `requirements.txt` to the version on PyPI, and read its release notes. If a filter, a field or an address changes, update the README and `config/tests.py`.

For new data with the same version there is nothing to change: Francesco starts a build without the cache from Koyeb. Go to step 3.

## 2. Open a PR

Wait until the CI passes: it imports the current ISTAT file and calls the API of the image. Merging deploys to production, so Francesco merges.

## 3. Check it online

The deploy takes some minutes. The version in `https://djangoistat.koyeb.app/api/schema/?format=json`, under `info`, is that of the package: wait until it is the new one. Then check that:

- `/comuni_italiani/comuni/?page_size=1` has the `count` of the ISTAT file;
- `/comuni_italiani/comuni/?search=roma` has Roma first;
- `/comuni_italiani/comuni/?denomination=FORLÌ` finds Forlì;
- `/` opens the documentation.

## 4. The map

If municipalities or their codes have changed, tell Francesco that the map of the portfolio needs `scripts/comuni.py`.

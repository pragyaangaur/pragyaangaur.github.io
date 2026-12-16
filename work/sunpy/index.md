# SunPy

December 2026. Section: Open source.

## Results

- Merged #8890: Half-pixel shift in differential_rotate for sub-full-disk maps
- Merged #8741: SUIT map dates drifting out of sync with the header
- Merged #8720: How much orbital eccentricity moves synodic rotation
- Merged #8706: HTML output for single-column time series
- Issue #8750: Carrying uncertainty through a TimeSeries, starting with sunspot numbers

## Story

My fix for a half-pixel shift in SunPy's differential_rotate merged as #8890. A zero-time rotation should leave the map untouched, and the new tests check that for both even and odd sized maps. My TimeSeries subclass preservation change is still a draft in #8891.

## Links

- [Project](https://github.com/sunpy/sunpy/pulls?q=author%3Apragyaangaur)

## See also

- [Max Planck Institute for Solar System Research](https://pragyaangaur.dev/work/mps/index.md)
- [EinsteinPy](https://pragyaangaur.dev/work/einsteinpy/index.md)
- [SETU](https://pragyaangaur.dev/work/setu/index.md)

By [Pragyaan Gaur](https://pragyaangaur.dev/). The full index is at https://pragyaangaur.dev/llms.txt and https://pragyaangaur.dev/index.json.

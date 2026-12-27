# SU2

Section: Open source.

## Results

- Merged #3048: P1 radiative wall heat flux added to TOTAL_HEATFLUX
- Merged #3021: Remove ellipsoidal HEAT_SOURCE for PYTHON_CUSTOM_SOURCE
- Merged #2940: Reject HEAT_SOURCE without radiation and fix its 3D ellipsoid test
- Merged #2897: Hicks-Henne camber deformation under MPI
- Merged #2867: Broken append and var_names paths in SU2.io

## Story

Pull request #2940 came out of the SkyCatcher simulations, where the reactor needed a heat source inside the flow. It fixes a 3D ellipsoid source bug and rejects a heat source when the P1 radiation model is absent. Review led me to replace the general hard-coded source with PYTHON_CUSTOM_SOURCE in #3021, and I added a P1 radiation Python heat source tutorial in su2code/Tutorials #90. All three pull requests have merged. #3048 followed on 27 December and adds the P1 radiative wall heat flux to TOTAL_HEATFLUX.

## Links

- [Project](https://github.com/su2code/SU2/pulls?q=author%3Apragyaangaur)

## See also

- [CAD and CFD](https://pragyaangaur.dev/work/sc-cad/index.md)
- [SunPy](https://pragyaangaur.dev/work/sunpy/index.md)
- [EinsteinPy](https://pragyaangaur.dev/work/einsteinpy/index.md)

By [Pragyaan Gaur](https://pragyaangaur.dev/). The full index is at https://pragyaangaur.dev/llms.txt and https://pragyaangaur.dev/index.json.

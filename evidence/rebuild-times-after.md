# Part A3 - Optimized Image Rebuild Times

The measurements simulate a one-line source-code change, followed by a Docker rebuild.

| Service | Original Rebuild Time | Optimized Rebuild Time |
|---|---:|---:|
| Links | 78.892 s | 3.027 s |
| Analytics | 72.351 s | 2.222 s |
| Analytics Worker | 81.533 s | 3.421 s |
| Cleanup | 11.728 s | 2.408 s |
| Redirect | 70.922 s | 2.396 s |
| Gateway | 2.012 s | 2.400 s |
| Web | 46.321 s | 5.860 s |

## Measurement method

For each service, a harmless comment was temporarily appended to an application source file or gateway configuration template. The Docker image was rebuilt using Measure-Command. The original file was restored in a finally block, and the temporary backup was removed.

The optimized Dockerfiles install dependencies before copying application source files. This allows Docker to reuse dependency layers when only application source files change.

## Observations

- Links rebuild time decreased from 78.892 to 3.027 seconds.
- Analytics rebuild time decreased from 72.351 to 2.222 seconds.
- Analytics Worker rebuild time decreased from 81.533 to 3.421 seconds.
- Cleanup rebuild time decreased from 11.728 to 2.408 seconds.
- Redirect rebuild time decreased from 70.922 to 2.396 seconds.
- Web rebuild time decreased from 46.321 to 5.860 seconds.
- Gateway rebuild time increased slightly from 2.012 to 2.400 seconds.

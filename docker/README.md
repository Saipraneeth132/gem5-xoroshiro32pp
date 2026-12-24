# Docker build prerequisites

No `Dockerfile` or `docker-compose.yml` was found at the root of the source
assignment, so none is included here.

To build and run gem5 with the Xoroshiro32PP SimObject, use the official gem5
Docker image instead:

    docker run --rm -v $(pwd):/gem5-xoroshiro32pp \
        ghcr.io/gem5/gem5:stable-23.0 \
        scons build/X86/gem5.opt -j$(nproc)

Then copy `src/prng/` into the gem5 source tree under `src/prng/` before
building (see `README.md` for the exact integration steps).

Note: gem5 builds are heavy (several GB of intermediate artifacts). This repo
intentionally excludes `build/`, `m5out/`, and any compiled objects via
`.gitignore`.

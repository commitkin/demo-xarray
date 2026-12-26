FROM python:3.13-bookworm@sha256:13fd93ea124518ab0c504b2eabd13e11d22706a958c82c0091b0399f22c2f82f
ENV OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_CONFIG_SETTINGS=build-dir=.build SOURCE_DATE_EPOCH=1792713600 PYTHONHASHSEED=0 \
    CFLAGS="-g0 -ffile-prefix-map=/work=." CXXFLAGS="-g0 -ffile-prefix-map=/work=."
COPY requirements.txt demo/build.lock /opt/demo/
RUN python -m pip download --only-binary=:all: --require-hashes -d /opt/commitkin/wheels -r /opt/demo/requirements.txt && \
    python -m pip download --only-binary=:all: --require-hashes -d /opt/commitkin/wheels -r /opt/demo/build.lock && \
    python -m pip install --no-index --find-links=/opt/commitkin/wheels ninja patchelf
COPY demo/packagecache/ /opt/demo/packagecache/
COPY demo/build.py /opt/demo/build.py

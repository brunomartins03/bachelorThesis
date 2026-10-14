# Lean 4 + Mathlib + REPL behind a small HTTP API.
FROM python:3.12-slim-bookworm

ARG LEAN_VERSION=v4.35.0
ARG MATHLIB_VERSION=v4.35.0
ARG REPL_VERSION=v4.35.0

RUN apt-get update \
    && apt-get install -y --no-install-recommends curl git ca-certificates \
    && rm -rf /var/lib/apt/lists/*

ENV ELAN_HOME=/opt/elan
ENV PATH=/opt/elan/bin:$PATH
RUN curl -sSf https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh \
    | sh -s -- -y --no-modify-path --default-toolchain leanprover/lean4:${LEAN_VERSION}

WORKDIR /opt
RUN git clone --depth 1 --branch ${REPL_VERSION} https://github.com/leanprover-community/repl.git \
    && cd repl && lake build repl

# Prebuilt Mathlib oleans from the cache, no source build.
RUN git clone --depth 1 --branch ${MATHLIB_VERSION} https://github.com/leanprover-community/mathlib4.git mathlib \
    && cd mathlib && lake exe cache get

# Declaration names for the /search endpoint.
COPY DumpNames.lean /opt/mathlib/DumpNames.lean
RUN cd mathlib && lake env lean DumpNames.lean && rm DumpNames.lean && wc -l /opt/mathlib_names.txt

RUN pip install --no-cache-dir "fastapi>=0.115" "uvicorn>=0.30"
COPY server.py /opt/service/server.py

ENV REPL_BIN=/opt/repl/.lake/build/bin/repl \
    MATHLIB_DIR=/opt/mathlib \
    NAMES_FILE=/opt/mathlib_names.txt \
    LEAN_VERSION=${LEAN_VERSION} \
    MATHLIB_VERSION=${MATHLIB_VERSION}
EXPOSE 8000
CMD ["uvicorn", "--app-dir", "/opt/service", "server:app", "--host", "0.0.0.0", "--port", "8000"]

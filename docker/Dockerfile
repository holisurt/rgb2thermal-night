# syntax=docker/dockerfile:1
# RGB -> thermal night LoRA for TherA: train / infer / eval (see docs/DOCKER.md). Build from the REPO ROOT:
#   docker build -f docker/Dockerfile -t rgb2thermal-night:0.6 .
# No weights and no data are baked in: mount /data, /weights, /runs, /cache/hf.
# Base: torch 2.11.0 + CUDA 12.8 = the versions of the Windows venv used for P6 (RTX 5060 Ti / Blackwell sm_120 needs cu128+).
FROM pytorch/pytorch:2.11.0-cuda12.8-cudnn9-runtime

ARG THERA_REPO=https://github.com/donkeymouse/TherA.git
ARG THERA_COMMIT=48b73942d2ac09c777da17aa6104961dc6395fde
ARG UID=1000
ARG GID=1000

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUTF8=1 PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 PIP_NO_CACHE_DIR=1 PIP_DISABLE_PIP_VERSION_CHECK=1 \
    DATA_ROOT=/data WEIGHTS_ROOT=/weights RUNS_ROOT=/runs THERA_ROOT=/opt/TherA \
    HF_HOME=/cache/hf TORCH_HOME=/cache/hf/torch \
    KIT=/workspace/code/thera_kit PY_VLM=/opt/venv-vlm/bin/python

RUN apt-get update \
 && apt-get install -y --no-install-recommends git ca-certificates libglib2.0-0 \
 && rm -rf /var/lib/apt/lists/*

# torch / CUDA of the base image must match the P6 venv (2.11.0 + cu128); numpy 1.26.4 (VLM env) needs Python <= 3.12
RUN python -c "import sys, torch; print(sys.version); print(torch.__version__, torch.version.cuda); \
assert torch.__version__.startswith('2.11.0'), torch.__version__; assert torch.version.cuda == '12.8', torch.version.cuda; \
assert sys.version_info[:2] <= (3, 12), sys.version"

COPY docker/requirements-docker.txt docker/requirements-vlm.txt /tmp/req/
RUN pip install -r /tmp/req/requirements-docker.txt \
 && python -m venv --system-site-packages /opt/venv-vlm \
 && /opt/venv-vlm/bin/pip install -r /tmp/req/requirements-vlm.txt \
 && python -c "import diffusers, peft, transformers, torchvision; print('main', diffusers.__version__, peft.__version__, transformers.__version__, torchvision.__version__)" \
 && /opt/venv-vlm/bin/python -c "import transformers, bitsandbytes, peft, torch; print('vlm', transformers.__version__, bitsandbytes.__version__, peft.__version__, torch.__version__)"

# TherA code (MIT) at the pinned commit + the project's patch (adds --skip-existing / --per-image-seed / _timing.csv).
COPY code/thera_kit/patch_thera.py /tmp/patch_thera.py
RUN git clone --quiet ${THERA_REPO} /opt/TherA \
 && git -C /opt/TherA checkout --quiet ${THERA_COMMIT} \
 && cd /opt/TherA && python /tmp/patch_thera.py \
 && git -C /opt/TherA rev-parse HEAD > /opt/TherA/COMMIT.txt \
 && rm -rf /opt/TherA/.git /tmp/patch_thera.py

RUN groupadd -g ${GID} app && useradd -m -u ${UID} -g ${GID} -s /bin/bash app \
 && mkdir -p /workspace /data /weights /runs /cache/hf \
 && chown -R app:app /workspace /data /weights /runs /cache

WORKDIR /workspace
COPY --chown=app:app code/thera_kit/ /workspace/code/thera_kit/
COPY --chown=app:app scripts/ /workspace/scripts/
COPY --chown=app:app docker/scripts/ /workspace/docker/scripts/
COPY --chown=app:app phase5_thera_diagnosis/C1/splits/ /workspace/meta/splits/
COPY --chown=app:app phase6_lora_finetune/night152_clean/ /workspace/meta/night152_clean/
COPY --chown=app:app phase6_lora_finetune/val12/ /workspace/meta/val12/
RUN chmod +x /workspace/docker/scripts/*.sh

USER app
VOLUME ["/data", "/weights", "/runs", "/cache/hf"]
ENV PATH=/workspace/docker/scripts:$PATH
CMD ["bash"]

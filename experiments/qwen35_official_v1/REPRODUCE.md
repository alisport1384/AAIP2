# Reproduce the bounded CPU inference probe

This is inference only, NOT a training recipe. Do not alter the production model.

1. Install CMake, Ninja, GNU time, a C++ compiler, Python requests and Jinja2 (tested Jinja2 3.1.6).
2. Clone llama.cpp and checkout `a4e5552dbbb8128d5a3335b7dafba40a45a24eac`.
3. Configure and build:

```sh
cmake -S llama.cpp -B build -G Ninja -DCMAKE_BUILD_TYPE=Release \
 -DGGML_NATIVE=OFF -DGGML_AVX2=ON -DGGML_FMA=ON -DGGML_F16C=ON \
 -DGGML_BMI2=OFF -DGGML_OPENMP=OFF -DGGML_LLAMAFILE=OFF \
 -DLLAMA_CURL=OFF -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_SERVER=OFF
cmake --build build --target llama-completion -j 2
```

These are x86_64 AVX2 flags, **not** ARMv7 or general legacy-x86 flags.

4. Download exactly `Qwen3.5-0.8B-Q4_0.gguf` from `ggml-org/Qwen3.5-0.8B-GGUF` revision `1c0b5292de5ccd62235595d1557c0d70d46c3d9d`; verify SHA256 `57d1997790d1744fba5b40a7317df71ea5e2acee28c47e78f0cce39c0703f8cf`. The recorded download helper uses the original workspace paths; adapt paths if needed.
5. From the AAIP2 repository root (this overwrites probe reports; copy prior evidence first):

```sh
QWEN35_RUNTIME=/absolute/path/build/bin/llama-completion \
QWEN35_GGUF=/absolute/path/model.gguf GNU_TIME=/usr/bin/time \
PYTHONPATH=src:scripts python scripts/aaip2_qwen35_gguf_probe.py
PYTHONPATH=src python -m unittest discover -s tests -p test_qwen35_probe_protocol.py -v
```

The official source config/tokenizer_config/chat_template at source revision `2fc06364715b967f1860aea9cf38778875588b17` are preserved here. No image input or vision projector was used. Each of 48 subprocesses reloads the model, uses 2 threads, greedy decoding, context 4096 and max 128 new tokens. Reports distinguish unchanged and native-aligned inputs, strict scoring and lossless single-call normalization. Token counts are estimated as decode eval-runs + 1 from llama.cpp logs; cap failures use that estimate. Greedy does not use a random sampler despite passing a seed; logs may display the sampler's default sentinel.

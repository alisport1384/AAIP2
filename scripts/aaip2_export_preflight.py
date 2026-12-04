#!/usr/bin/env python3
"""Exercise the pinned real converter, quantizer and llama-server before the long train ends.

Uses a randomly initialized single-layer Qwen2, never the user's model. This tests
infrastructure, not model quality. No network-facing server is left running.
"""
from pathlib import Path
import json
import os
import subprocess
import sys
import time
import urllib.request
import aaip2_run as pipeline


def main():
    import torch
    from transformers import AutoTokenizer, Qwen2Config, Qwen2ForCausalLM
    root = pipeline.WORK / 'export_preflight'
    root.mkdir(parents=True, exist_ok=True)
    tokenizer = AutoTokenizer.from_pretrained('Qwen/Qwen2.5-0.5B-Instruct', revision=pipeline.MODEL_REVISION)
    torch.set_num_threads(4)
    model = Qwen2ForCausalLM(Qwen2Config(vocab_size=151936, hidden_size=256, intermediate_size=512,
        num_hidden_layers=1, num_attention_heads=4, num_key_value_heads=2,
        tie_word_embeddings=True, max_position_embeddings=4096, rope_theta=1000000.0))
    model.to(torch.float16).save_pretrained(root / 'hf', safe_serialization=True)
    tokenizer.save_pretrained(root / 'hf')
    del model
    pipeline.build_llama()
    pipeline.run(sys.executable, str(pipeline.LLAMA / 'convert_hf_to_gguf.py'), str(root / 'hf'),
        '--outtype', 'f16', '--outfile', str(root / 'tiny-f16.gguf'))
    pipeline.run(str(pipeline.LLAMA / 'build/bin/llama-quantize'), str(root / 'tiny-f16.gguf'),
        str(root / 'tiny-Q4_K_M.gguf'), 'Q4_K_M')
    log = (root / 'server.log').open('w')
    proc = subprocess.Popen([str(pipeline.LLAMA / 'build/bin/llama-server'), '-m', str(root / 'tiny-Q4_K_M.gguf'),
        '--host', '127.0.0.1', '--port', '8099', '-c', '2048', '--parallel', '1', '-t', '4',
        '--no-webui', '-ngl', '0', '--jinja'], stdout=log, stderr=subprocess.STDOUT)
    try:
        deadline = time.monotonic() + 60
        while time.monotonic() < deadline:
            if proc.poll() is not None:
                raise RuntimeError('server failed: ' + (root / 'server.log').read_text()[-3000:])
            try:
                with urllib.request.urlopen('http://127.0.0.1:8099/health', timeout=2) as response:
                    if response.status == 200:
                        break
            except Exception:
                time.sleep(1)
        else:
            raise RuntimeError('server health deadline expired')
        request = urllib.request.Request('http://127.0.0.1:8099/v1/chat/completions',
            data=json.dumps({'model':'tiny','messages':[{'role':'user','content':'Hello'}],
                             'max_tokens':8, 'temperature':0}).encode(),
            headers={'Content-Type':'application/json'}, method='POST')
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.load(response)
        assert result.get('choices'), result
        print('EXPORT_AND_SERVER_PREFLIGHT_PASSED (random tiny model; not a quality result)', flush=True)
    finally:
        proc.terminate()
        proc.wait(timeout=20)
        log.close()


if __name__ == '__main__':
    main()

"""Reproduce the public compact-model/Space publication without hard-coded keys.
HF_TOKEN is required. TAVILY_API_KEY is optional and uploaded only as a Secret.
This script creates only static Spaces; no paid hardware is requested.
"""
import argparse
import os
import tempfile
import shutil
from pathlib import Path
from huggingface_hub import HfApi

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--namespace', default='AliErfun')
    parser.add_argument('--component', choices=['model', 'space', 'all'], default='space')
    parser.add_argument('--weights-dir', type=Path)
    args = parser.parse_args()
    api = HfApi(token=os.environ['HF_TOKEN'])
    deploy = ROOT / 'deploy/huggingface'
    if args.component in ('model', 'all'):
        if args.weights_dir is None:
            parser.error('--weights-dir is required for model publication')
        repo = args.namespace + '/AAIP2-Qwen3-0.6B'
        api.create_repo(repo, repo_type='model', private=False, exist_ok=True)
        api.upload_folder(repo_id=repo, folder_path=str(deploy/'model-card'))
        for name in ('AAIP2-Qwen3-Core-Q4_K_M.gguf', 'AAIP2-Critic-r4.gguf'):
            api.upload_file(repo_id=repo, path_or_fileobj=str(args.weights_dir/name), path_in_repo=name)
        print('https://huggingface.co/' + repo)
    if args.component in ('space', 'all'):
        repo = args.namespace + '/AAIP2-Chat'
        api.create_repo(repo, repo_type='space', space_sdk='static', private=False, exist_ok=True)
        if os.getenv('TAVILY_API_KEY'):
            api.add_space_secret(repo, key='TAVILY_API_KEY', value=os.environ['TAVILY_API_KEY'])
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            current = ROOT/'deploy/cloudflare-browser'
            if current.exists():
                shutil.copy2(current/'hf-landing.html', tmp/'index.html')
                shutil.copy2(current/'hf-space-readme.md', tmp/'README.md')
                shutil.copytree(current, tmp/'cloudflare', ignore=shutil.ignore_patterns('node_modules', 'dist', '.wrangler', '__pycache__', '*.pyc', '.dev.vars', '.env*'))
                shutil.copytree(ROOT/'experiments/cloudflare_browser', tmp/'cloudflare-reports')
                checkpoint = ROOT/'docs/aaip2/CHECKPOINT-CHAT-CLARITY-v1-fa.md'
                if not checkpoint.exists():
                    checkpoint = ROOT/'docs/aaip2/CHECKPOINT-LOCAL-GGUF-v1-fa.md'
                if not checkpoint.exists():
                    checkpoint = ROOT/'docs/aaip2/CHECKPOINT-CLOUDFLARE-BROWSER-v1-fa.md'
            else:
                for src in deploy.iterdir():
                    if src.is_file():
                        shutil.copy2(src, tmp/src.name)
                shutil.copytree(ROOT/'experiments/huggingface_deployment', tmp/'reports')
                checkpoint = ROOT/'docs/aaip2/CHECKPOINT-HF-DEPLOYMENT-v1-fa.md'
            if checkpoint.exists():
                shutil.copy2(checkpoint, tmp/checkpoint.name)
            api.upload_folder(repo_id=repo, repo_type='space', folder_path=str(tmp),
                              ignore_patterns=['*.pyc', '__pycache__/*'])
        print('https://huggingface.co/spaces/' + repo)


if __name__ == '__main__':
    main()

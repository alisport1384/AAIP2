"""Index existing CPU training evidence without training, inference or network calls.
Run from any directory: python scripts/aaip2_document_cpu_history.py
Hashes identify local evidence; they do not independently validate its claims.
"""
from pathlib import Path
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'experiments/cpu_only_retrospective_v1'
INDEX = ROOT / 'docs/aaip2/CPU-ONLY-EVIDENCE-INDEX-fa.md'


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    tracked = subprocess.check_output(['git', 'ls-files'], cwd=ROOT, text=True).splitlines()
    selected = []
    code = {
        'README.md', 'configs/ACTIVE-TRAINING.json', 'requirements-ci-cpu.txt',
        '.github/actions/cpu-env/action.yml',
        '.github/workflows/aaip2_cpu_verified.yml',
        '.github/workflows/aaip2_qwen3_train.yml',
        '.github/workflows/aaip2_qwen3_ultimate.yml',
        'scripts/aaip2_qwen3_prepare.py', 'scripts/aaip2_qwen3_train.py',
        'scripts/aaip2_ultimate_data.py', 'scripts/aaip2_ultimate_train.py',
        'scripts/aaip2_ultimate_control.py', 'src/aaip/training/durable.py',
        'src/aaip/training/sharded.py', 'deploy/cloudflare-browser/main.js',
        'deploy/cloudflare-browser/worker.js', 'deploy/cloudflare-browser/quality.js',
    }
    for name in tracked:
        if name.startswith('experiments/cpu_only_retrospective_v1/'):
            continue
        if name.startswith(('experiments/', 'docs/')) or name in code:
            path = ROOT / name
            if path.is_file():
                selected.append(path)
    # Include this request's untracked docs and the freshly saved API evidence.
    selected.extend((ROOT/'docs/aaip2').glob('CPU-ONLY-*.md'))
    selected = sorted(set(p for p in selected if p != INDEX))
    recheck = OUT/'export-run-recheck.json'
    if recheck.exists():
        selected.append(recheck)
    rows = []
    for path in selected:
        raw = path.read_bytes()
        rows.append({'path': path.relative_to(ROOT).as_posix(), 'bytes': len(raw),
                     'sha256': hashlib.sha256(raw).hexdigest()})
    manifest = {
        'scope': 'Local evidence inventory, not independent re-execution or certification',
        'source_head_before_documentation': 'bcaa3c320fa6e6bc0753b5dd1760308c6ca7d5c4',
        'timestamp_policy': 'Upstream future/inconsistent dates preserved, not reconciled',
        'training_launched': False, 'inference_launched': False,
        'git_history_note': 'Working clone is shallow; narrative derives from preserved reports, not a complete local Git log.',
        'files': rows,
    }
    (OUT/'evidence-manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    lines = [
        '# نمایهٔ شواهد آموزش CPU-only', '',
        'این نمایه محل شواهد را ثبت می‌کند؛ وجود فایل یا SHA به معنی تأیید معنایی تمام ادعاهای آن نیست.',
        'همهٔ runهای تاریخی در این نوبت دوباره اجرا یا از API خوانده نشده‌اند. بازخوانی تازهٔ export جدا ثبت شده است.',
        'clone محلی shallow است؛ تاریخچه از گزارش‌های حفظ‌شده بازسازی شده، نه ادعای مشاهدهٔ تمام commitهای قدیمی.', '',
        '- [گزارش تاریخچه](CPU-ONLY-TRAINING-HISTORY-fa.md)',
        '- [نقشهٔ پیشنهادی](CPU-ONLY-IMPROVEMENT-ROADMAP-fa.md)',
        '- [Manifest بایت و SHA فایل‌های شواهد](../../experiments/cpu_only_retrospective_v1/evidence-manifest.json)',
        '- [بازخوانی تازهٔ وضعیت export](../../experiments/cpu_only_retrospective_v1/export-run-recheck.json)', '',
        '## گزارش‌ها و پروتکل‌های هر آزمایش', '',
        'ترتیب زیر الفبایی است، نه خط زمانی. شناسه‌ها از متن گزارش استخراج شده‌اند؛ به معنی بازتأیید مستقل API نیستند.', '',
        '| پوشه | سند | شناسه‌های run درج‌شده در سند |',
        '|---|---|---|',
    ]
    for path in sorted((ROOT/'experiments').glob('*/*.md')):
        if path.parent == OUT:
            continue
        text = path.read_text()
        ids = sorted(set(re.findall(r'(?:actions/runs/|\brun\s*\*{0,2}\s*)(\d{10,12})', text)))
        rel = path.relative_to(ROOT).as_posix()
        lines.append(f'| `{path.parent.name}` | [{path.name}](../../{rel}) | '+(', '.join(ids) or 'به سند/JSON همراه رجوع شود')+' |')
    lines += ['', '## اسناد و کد اجرایی کلیدی', '']
    for name in sorted(code | {
        'docs/ACTIVITY-AND-CHECKPOINT-fa.md', 'docs/16-current-training-contract-fa.md',
        'docs/aaip2/RESEARCH-AND-COUNTEREXAMPLES.md',
        'experiments/ultimate_full_training/completion-audit.json',
        'experiments/ultimate_full_training/final-export-verified.json',
        'experiments/ultimate_full_training/data-read-evidence.json',
        'experiments/ultimate_full_training/run-47623793005-evidence/curriculum.json',
        'experiments/huggingface_deployment/training-completion-api-evidence.json',
        'experiments/cloudflare_browser/clarity-browser.json',
    }):
        if (ROOT/name).exists():
            lines.append(f'- [{name}](../../{name})')
    lines += ['', '## بازتولید نمایه', '',
              '`python scripts/aaip2_document_cpu_history.py` فقط فایل‌های محلی را فهرست و hash می‌کند؛ شبکه، آموزش و inference ندارد.',
              f'در این snapshot، {len(rows)} فایل در manifest ثبت شده‌اند. تغییر فایل پس از تولید، SHA را قدیمی می‌کند؛ پس از ویرایش دوباره اجرا شود.', '']
    INDEX.write_text('\n'.join(lines))
    print(f'Indexed {len(rows)} evidence files; no model execution.')


if __name__ == '__main__':
    build()

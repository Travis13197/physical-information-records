"""Recompute the paper's reference datasets and numerical checks from a local checkout."""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import tempfile
import time
from importlib.metadata import version

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'


def compare(actual, expected, path):
    """Require exact structure and exact strings/integers; allow solver roundoff in floats."""
    if isinstance(expected, dict) and isinstance(actual, dict):
        if actual.keys() != expected.keys():
            raise ValueError(f'{path}: different keys {actual.keys() ^ expected.keys()}')
        for key in expected:
            compare(actual[key], expected[key], f'{path}.{key}')
    elif isinstance(expected, list) and isinstance(actual, list):
        if len(actual) != len(expected):
            raise ValueError(f'{path}: expected {len(expected)} entries, found {len(actual)}')
        for index, (value, target) in enumerate(zip(actual, expected)):
            compare(value, target, f'{path}[{index}]')
    elif isinstance(expected, float) and type(actual) in (int, float):
        absolute_tolerance = 0.0 if path.startswith('protocol_power.json') else 1e-10
        if not math.isfinite(actual) or not math.isclose(
            actual, expected, rel_tol=1e-9, abs_tol=absolute_tolerance
        ):
            raise ValueError(f'{path}: {actual!r} differs from {expected!r}')
    elif type(actual) is not type(expected) or actual != expected:
        raise ValueError(f'{path}: {actual!r} differs from {expected!r}')


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def table_from_manuscript():
    lines = (ROOT / 'paper' / 'Preprint.md').read_text(encoding='utf-8').splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith('**Table 1.'))
    rows = []
    for line in lines[start + 1:]:
        if not line.startswith('|'):
            if rows:
                break
            continue
        cells = [s.strip().strip('$') for s in line.strip('|').split('|')]
        if all(re.fullmatch(r'\d+/\d+', s) for s in cells[-3:]):
            rows.append(cells[-3:])
    settings = [(2, '4/5;1/5', 'classical_bit'), (2, '4/5;1/5', 'qubit'),
                (2, '1/2;1/2', 'either'), (3, '1/2;1/2;1/2', 'classical_bit'),
                (3, '1/2;1/2;1/2', 'qubit')]
    buf = io.StringIO(newline='')
    writer = csv.writer(buf, lineterminator='\n')
    writer.writerow(['inputs', 'visibility_vector', 'carrier', 'forecast_only',
                     'separate_readouts_exact', 'common_dial_exact'])
    for setup, values in zip(settings, rows, strict=True):
        writer.writerow([*setup, *values])
    return buf.getvalue()


def run(args):
    import numpy
    from PIL import Image, ImageChops

    if not __debug__:
        raise SystemExit('Run Python without -O so the scientific assertions are active.')
    output = ROOT / 'outputs'
    output.mkdir(exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix='run-', dir=output))
    print(f'Output directory: {work}', flush=True)
    env = {**os.environ, 'PYTHONUTF8': '1', 'MPLBACKEND': 'Agg', 'PYTHONDONTWRITEBYTECODE': '1'}
    env.pop('PYTHONOPTIMIZE', None)
    report = {'mode': args.mode, 'python': platform.python_version(), 'numpy': numpy.__version__,
              'scipy': version('scipy'), 'matplotlib': version('matplotlib'), 'steps': {},
              'datasets': [], 'pixel_comparisons': {}, 'status': 'running'}

    def step(script, *options, json_stdout=False):
        start = time.monotonic()
        log = work / (script + '.log')
        with log.open('w', encoding='utf-8') as stream:
            if json_stdout:
                with (work / 'panel-values.json').open('w', encoding='utf-8') as dest:
                    proc = subprocess.run([sys.executable, '-B', str(ROOT / 'src' / (script + '.py')), *options],
                                          cwd=work, env=env, stdout=dest, stderr=stream)
            else:
                proc = subprocess.run([sys.executable, '-B', str(ROOT / 'src' / (script + '.py')), *options],
                                      cwd=work, env=env, stdout=stream, stderr=subprocess.STDOUT)
        report['steps'][script] = {'exit_code': proc.returncode, 'seconds': round(time.monotonic() - start, 3)}
        if proc.returncode:
            last = log.read_text(encoding='utf-8', errors='replace').splitlines()[-8:]
            raise RuntimeError(f'{script} exited {proc.returncode}. See {log}\n' + '\n'.join(last))
        print(f'PASS  {script}', flush=True)

    def dataset(filename, version_fields=()):
        new = read_json(work / filename)
        saved = read_json(DATA / filename)
        for field in version_fields:
            new.pop(field)
            saved.pop(field)
        compare(new, saved, filename)
        report['datasets'].append(filename)

    try:
        if args.mode in ('quick', 'full'):
            step('check_revision')
            step('verify_supplement_certificates')
            table = table_from_manuscript()
            if table != (DATA / 'table-1.csv').read_text(encoding='utf-8'):
                raise ValueError('Table 1 in the manuscript differs from data/table-1.csv')
            (work / 'table-1.csv').write_text(table, encoding='utf-8', newline='\n')
            report['datasets'].append('table-1.csv')
        if args.mode == 'full':
            for name in ('verify_common_dial', 'verify_cat_information', 'independent_verify',
                         'independent_theory_check', 'interface_closure_check'):
                step(name)
            step('independent_science_checks', '--matrices')
            step('compute_frontier', '--no-plot')
            step('four_bit_three_messages', '--json', str(work / 'four_bit_three_messages.json'))
            dataset('four_bit_three_messages.json')
            step('check_partition_support')
            step('protocol_power', '--json', str(work / 'protocol_power.json'))
            dataset('protocol_power.json', ('python', 'numpy', 'scipy'))
            step('final_math_check', '--power')
        if args.mode in ('figures', 'full'):
            step('check_figures', json_stdout=True)
            dataset('panel-values.json')
            figures = work / 'figures'
            step('render_figures', '--language', args.language, '--data', str(work / 'panel-values.json'),
                 '--output-dir', str(figures))
            en = {'frontier_en.png', 'common_dial_en.png', 'cat_information.png', 'cat_information_science.png'}
            zh = {'frontier.png', 'common_dial_cn.png', 'cat_information_zh.png'}
            expected = {'en': en, 'zh': zh, 'all': en | zh}[args.language]
            if {f.name for f in figures.glob('*.png')} != expected:
                raise RuntimeError('The rendered figure set differs from the requested language set.')
            for name in sorted(expected):
                with Image.open(figures / name) as new, Image.open(ROOT / 'paper' / 'figures' / name) as ref:
                    if new.size != ref.size or new.size != (3900, 1740):
                        raise ValueError(f'{name}: unexpected raster size {new.size}')
                    same = ImageChops.difference(new.convert('RGB'), ref.convert('RGB')).getbbox() is None
                    report['pixel_comparisons'][name] = same
                    if args.strict_pixels and not same:
                        raise ValueError(f'{name}: different pixels; check fonts and renderer versions.')
        report['status'] = 'passed'
    except Exception as error:
        report.update(status='failed', error=str(error))
        raise
    finally:
        (work / 'report.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(f"Passed {len(report['steps'])} programs. Report: {work / 'report.json'}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', nargs='?', choices=('quick', 'figures', 'full'), default='full')
    parser.add_argument('--language', choices=('en', 'zh', 'all'), default='en', help='figure labels to render')
    parser.add_argument('--strict-pixels', action='store_true', help='require identical RGB rasters in the render step')
    options = parser.parse_args()
    if options.mode == 'quick' and (options.strict_pixels or options.language != 'en'):
        parser.error('quick mode does not render figures')
    run(options)

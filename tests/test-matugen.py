#!/usr/bin/env python3
"""Render the companion templates without app hooks or user configuration."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import tomllib

root = Path(__file__).resolve().parents[1] / 'matugen'
templates = {
    'zed': 'dux/templates/dank-zed.json',
    'herdr': 'herdr/herdr-theme.toml',
    'herdr_app': 'herdr/herdr-app-theme.json',
    'trilium': 'trilium/trilium-theme.css',
    'plannotator': 'plannotator/plannotator-theme.css',
    'strata': 'strata/strata-theme.toml',
    'fuzzel': 'fuzzel/fuzzel-colors.ini',
    'quarto': 'quarto/quarto-matugen.scss',
    'quarto_dark': 'quarto/quarto-matugen-dark.scss',
    'quarto_light': 'quarto/quarto-matugen-light.scss',
    'orca': 'orca/orca-theme.json',
    'orca_terminal': 'orca/orca-terminal.json',
}
with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    env = {'HOME': tmp, 'XDG_CONFIG_HOME': tmp, 'XDG_CACHE_HOME': tmp,
           'PATH': os.environ['PATH'], 'LANG': 'C.UTF-8'}
    config = work / 'config.toml'
    config.write_text('[config]\n' + ''.join(
        f'[templates.{name}]\ninput_path = {json.dumps(str(root / src))}\n'
        f'output_path = {json.dumps(str(work / name))}\n'
        for name, src in templates.items()))
    rendered = {}
    zed = json.loads((root / 'zed/settings.fragment.json').read_text())['theme']
    assert zed['mode'] == 'system'
    for mode in ('light', 'dark'):
        # Dux supplies its own 16 terminal colors in addition to Matugen's scheme.
        palette = {f'color{i}': {m: {'hex': f'#{i:02x}bb{value}'}
                   for m, value in [('dark', '11'), ('light', 'ee'),
                                    ('default', '11' if mode == 'dark' else 'ee')]}
                   for i in range(16)}
        (work / 'palette.json').write_text(json.dumps({'dank16': palette, 'dank16term': palette}))
        subprocess.run(['matugen', 'color', 'hex', '#6741bc', '-c', str(config),
                        '-m', mode, '--import-json', str(work / 'palette.json')],
                       cwd=work, env=env, check=True)
        rendered[mode] = {}
        for name, src in templates.items():
            path = work / name
            contents = path.read_text()
            assert contents.strip() and '{{' not in contents and '<*' not in contents, name
            rendered[mode][name] = contents
            if src.endswith('.json'):
                json.loads(contents)
            if src.endswith('.toml'):
                tomllib.loads(contents)
            path.unlink()
        themes = json.loads(rendered[mode]['zed'])['themes']
        for choice in ('light', 'dark'):
            assert any(t['name'] == zed[choice] and
                       t['appearance'] == choice for t in themes)
        assert ':root:root' in rendered[mode]['trilium']
        assert tomllib.loads(rendered[mode]['herdr'])['theme']['custom']['green'] == palette['color2']['default']['hex']
        print(f'{mode}: {len(templates)} templates rendered')
    for name in ('herdr', 'herdr_app', 'strata', 'fuzzel', 'quarto'):
        assert rendered['light'][name] != rendered['dark'][name], name
    for name in ('quarto_light', 'quarto_dark'):
        assert rendered['light'][name] == rendered['dark'][name], name

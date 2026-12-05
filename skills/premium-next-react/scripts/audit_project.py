#!/usr/bin/env python3
"""Fail closed on the declared GSAP contract. This is not a browser test."""
import argparse
import json
import re
from pathlib import Path

def audit(root, data):
    errors = []
    def source(value, label):
        path = (root / str(value or '')).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            errors.append(f'{label}: missing or out-of-root file {value!r}')
            return ''
        return path.read_text(encoding='utf-8', errors='replace')
    if data.get('schema_version') != 1 or data.get('status') != 'ready':
        errors.append('Use schema version 1 with status ready, not the example.')
    if data.get('framework') not in {'nextjs', 'react'}:
        errors.append('Framework must be react or nextjs.')
    deps = (root / 'package.json')
    if not deps.is_file() or 'gsap' not in json.loads(deps.read_text()).get('dependencies', {}):
        errors.append('Declare GSAP as a runtime dependency in the selected app.')
    routes = data.get('routes', [])
    if not routes or not any(r.get('path') == '/' for r in routes):
        errors.append('Include the project root route (or its documented review scope).')
    route_paths = set()
    for route in routes:
        path = route.get('path','')
        if not path.startswith('/') or path in route_paths:
            errors.append(f'{path!r}: route must be unique and start with /.')
        route_paths.add(path)
        sections = route.get('sections', [])
        short = route.get('kind') in {'utility','focused-edit','dashboard'} and bool(route.get('short_reason'))
        floor = 7 if route.get('seven_explicitly_requested') is True else 8
        if not short and len(sections) < floor:
            errors.append(f'{path}: expected at least {floor} purpose-specific sections.')
        ids = set()
        families = set()
        scroll = 0
        for section in sections:
            ident = section.get('id')
            label = f'{path} {ident}'
            if not ident or ident in ids:
                errors.append(f'{label}: missing or duplicate section ID.')
            ids.add(ident)
            for key in ('purpose','selector','recipe','family','trigger','start_state','end_state','mobile','reduced_motion'):
                if not str(section.get(key,'')).strip():
                    errors.append(f'{label}: missing {key}.')
            families.add(section.get('family'))
            if section.get('scroll_linked') is True:
                scroll += 1
            code = source(section.get('animation_source'), label)
            if section.get('engine') != 'gsap' or not re.search(r'\bgsap\.(?:timeline|to|from|fromTo|quickTo|set)\s*\(', code):
                errors.append(f'{label}: no declared GSAP treatment and matching source call.')
            if section.get('scroll_linked') and not re.search(r'ScrollTrigger|scrollTrigger\s*:',code):
                errors.append(f'{label}: scroll-linked treatment requires ScrollTrigger source.')
            evidence = section.get('runtime_evidence', [])
            if not isinstance(evidence, list) or not evidence:
                errors.append(f'{label}: missing evidence artifact.')
            else:
                for value in evidence:
                    source(value, f'{label} evidence')
        if not short and (len(families - {None,''}) < 4 or scroll < 2):
            errors.append(f'{path}: need at least four families and two scroll-linked sections.')
    for art in data.get('illustrations',[]):
        label = f'illustration {art.get("id","?")}'
        code = source(art.get('source'), label)
        if art.get('controls') is not False or art.get('mode') not in {'finite','scroll-linked'}:
            errors.append(f'{label}: requires no controls and finite or scroll-linked animation.')
        if art.get('mode') == 'finite' and (not isinstance(art.get('duration_seconds'),(int,float)) or not 0 < art['duration_seconds'] <= 5):
            errors.append(f'{label}: finite autoplay duration must be greater than 0 and at most 5 seconds.')
        if not art.get('reduced_motion'):
            errors.append(f'{label}: document the complete still fallback.')
        if re.search(r'<(?:img|image|video|iframe)\b|data:image/', code, re.I):
            errors.append(f'{label}: prohibited image or embedded media in the declared source.')
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',default='.',type=Path)
    parser.add_argument('--manifest',default='motion-manifest.json',type=Path)
    args=parser.parse_args()
    root=args.root.resolve()
    manifest=args.manifest if args.manifest.is_absolute() else root/args.manifest
    try:
        errors=audit(root,json.loads(manifest.read_text()))
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        print(f'Invalid input: {exc}')
        return 1
    if errors:
        print('\n'.join(f'FAIL: {e}' for e in errors))
        return 1
    print('Static contract passed. Verify actual runtime motion and keyboard behavior separately.')
    return 0
if __name__ == '__main__':
    raise SystemExit(main())

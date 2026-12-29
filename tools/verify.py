#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,sys
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'manifest.json').read_text(encoding='utf-8'))
records=manifest['records']
ids=[r['id'] for r in records]
assert len(ids)==len(set(ids)), 'IDs dupliqués'
for r in records+manifest['attachments']:
    p=root/r['path']
    assert p.is_file(), f'Fichier manquant : {p}'
    b=p.read_bytes()
    assert len(b)==r['bytes'], f'Taille incorrecte : {p}'
    assert hashlib.sha256(b).hexdigest()==r['sha256'], f'Empreinte incorrecte : {p}'
for r in records:
    assert not r['training_eligible']
    assert (r['status']=='original_verifie') == r['path'].startswith('datasets/')
archive=json.loads((root/'archive/sources/PROVENANCE.json').read_text())
assert archive==manifest['attachments']
indexed=[json.loads(l) for l in (root/'indexes/originaux.jsonl').read_text().splitlines() if l.strip()]
assert len(indexed)==sum(r['status']=='original_verifie' for r in records)
lookup={r['id']:r for r in records}
for e in indexed:
    r=lookup[e['id']]
    assert e['sha256']==r['sha256']
    assert e['prompt_text']==(root/r['path']).read_text(encoding='utf-8-sig')
    assert not e['training_eligible']
recon=[json.loads(l) for l in (root/'indexes/reconstitutions.jsonl').read_text().splitlines() if l.strip()]
assert recon==[r for r in records if r['status']=='reconstitution_non_verbatim'] or {r['id'] for r in recon}=={r['id'] for r in records if r['status']=='reconstitution_non_verbatim'}
ex=[json.loads(l) for l in (root/'evaluation/exercices-candidats.jsonl').read_text().splitlines() if l.strip()]
assert all(set(e['related_records'])<=set(ids) and not e['training_eligible'] and e['expected_output'] is None for e in ex)
print(f'OK — {len(records)} entrées ; {len(indexed)} originaux ; {len(recon)} reconstitutions ; {len(manifest["attachments"])} pièces ; {len(ex)} exercices.')

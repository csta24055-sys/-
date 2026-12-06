"""Shared constants and helpers for the research ledger tools.

All ledgers are JSONL (one object per line). This module defines the record kinds,
their file locations, ID namespaces and controlled vocabularies so that check.py,
merge_inbox.py and the tests use one definition (single source of truth).
"""
from pathlib import Path
import csv, hashlib, json, re

ROOT = Path(__file__).resolve().parents[1]

# kind -> (relative ledger path, ID prefix letter)
KINDS = {
    'sources': ('evidence/sources.jsonl', 'S'),
    'reviews': ('evidence/reviews.jsonl', 'R'),
    'claims': ('evidence/claims.jsonl', 'C'),
    'metrics': ('evidence/metrics.jsonl', 'M'),
    'hypotheses': ('evidence/hypotheses.jsonl', 'H'),
    'validations': ('evidence/validations.jsonl', 'V'),
    'transfers': ('shared/transfers.jsonl', 'X'),
    'counterexamples': ('shared/counterexamples.jsonl', 'K'),
}

# <letter>-<NAMESPACE>-<serial>; namespace = owner prefix chosen per task, e.g. TEPCO-G, TEPCO-E, PWR-G, CORE
ID_RE = re.compile(r'^([SRCMHVXK])-([A-Z][A-Z0-9_]*(?:-[A-Z0-9_]+)*)-(\d{2,4})$')
# IDs as they appear inside report / note prose
TEXT_ID_RE = re.compile(r'(?<![A-Za-z0-9_\-])([SRCMHVXK]-[A-Z][A-Z0-9_]*(?:-[A-Z0-9_]+)*-\d{2,4})(?![A-Za-z0-9_])')

VOCAB = {
    'task_status': {'planned', 'running', 'reviewed', 'verified', 'done', 'blocked', 'stale'},
    'access_status': {'full', 'partial', 'metadata_only', 'not_retrieved', 'out_of_scope'},
    'review_coverage': {'full', 'partial', 'excerpt', 'metadata'},
    'claim_kind': {'fact', 'inference', 'interpretation', 'estimate'},
    'layer': {'general', 'equipment', 'shared'},
    'relation': {'support', 'contradict', 'context'},
    'hypothesis_status': {'candidate', 'registered', 'supported', 'partially_supported', 'refuted',
                          'revised', 'rejected', 'untestable', 'superseded'},
    'transfer_status': {'proposed', 'testing', 'supported', 'partially_supported', 'refuted', 'not_applicable'},
    'counterexample_status': {'open', 'returned', 'revalidated', 'resolved'},
    'verdict': {'supports', 'contradicts', 'mixed', 'inconclusive'},
}
WEIGHT_KEYS = ('reliability', 'independence', 'directness', 'temporal_fit', 'quantitative_support')
VOCAB.update({
    'storage_permission': {'full_copy_allowed', 'excerpt_only', 'index_only', 'prohibited', 'unknown'},
    'issue_severity': {'critical', 'major', 'minor'},
    'issue_status': {'open', 'fixed', 'rechecked', 'resolved', 'wontfix'},
})
# field -> required python type, checked before any set/iteration (prevents crashes and str-as-list confusion)
TYPES = {
    'sources': {'id': str, 'company_ids': list, 'locator': str},
    'reviews': {'id': str, 'source_id': str},
    'claims': {'id': str, 'company_id': str, 'layer': str, 'statement': str, 'kind': str, 'evidence': list},
    'metrics': {'id': str, 'source_id': str, 'company_id': str},
    'hypotheses': {'id': str, 'company_ids': list, 'layer': str, 'statement': str, 'claim_ids': list, 'status': str},
    'validations': {'id': str, 'hypothesis_id': str},
    'transfers': {'id': str, 'hypothesis_id': str, 'validation_ids': list, 'status': str},
    'counterexamples': {'id': str, 'claim_ids': list, 'status': str, 'affected_companies': list},
}
SECRET_RE = re.compile(r'(sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|xox[abp]-[A-Za-z0-9-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)')
SECRET_QUERY_RE = re.compile(r'[?&](token|sig|signature|key|apikey|api_key|session|auth|X-Amz-[A-Za-z]+)=', re.I)


def type_errors(kind, r):
    out = []
    for k, t in TYPES.get(kind, {}).items():
        if k in r and not isinstance(r[k], t):
            out.append(f'{kind}:{r.get("id")!r} field {k} must be {t.__name__}')
    return out


def load_json(rel):
    return json.loads((ROOT / rel).read_text(encoding='utf-8'))


def csvrows(rel):
    with (ROOT / rel).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def write_csv(rel, rows, fieldnames):
    with (ROOT / rel).open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, '') for k in fieldnames})


def read_jsonl(path):
    """Return (records, errors) for an absolute path; blank lines ignored."""
    out, errs = [], []
    p = Path(path)
    if not p.exists():
        return out, errs
    for n, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            continue
        try:
            r = json.loads(line)
        except ValueError:
            errs.append(f'{p}:{n} invalid JSON')
            continue
        if not isinstance(r, dict):
            errs.append(f'{p}:{n} not an object')
            continue
        out.append(r)
    return out, errs


def append_jsonl(rel, records):
    p = ROOT / rel
    with p.open('a', encoding='utf-8') as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def normalize_locator(loc):
    """Canonical form of a URL/bibliographic locator for duplicate-original detection."""
    if not isinstance(loc, str):
        return ''
    s = loc.strip()
    m = re.match(r'^(https?://)?([^/\s]+)(/[^\s#]*)?', s, re.I)
    if m and ('.' in m.group(2)) and (m.group(1) or s.lower().startswith('www.')):
        host = m.group(2).lower()
        if host.startswith('www.'):
            host = host[4:]
        path = (m.group(3) or '').rstrip('/')
        return host + path
    return re.sub(r'\s+', ' ', s).lower()


def layer_of_id(rid):
    """Research layer implied by a record ID's namespace: 'general', 'equipment', 'shared' or None.

    Namespaces: <CID>-G / <CID>-GR / <CLUSTER>-G / ALL-G / XG -> general; ...-E / -ER / XE -> equipment; CORE -> shared.
    """
    m = ID_RE.match(rid or '')
    if not m:
        return None
    seg = m.group(2).split('-')[-1]
    if seg == 'CORE':
        return 'shared'
    if seg in ('XG',) or seg[0] == 'G':
        return 'general'
    if seg in ('XE',) or seg[0] == 'E':
        return 'equipment'
    return None

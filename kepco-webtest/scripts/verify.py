#!/usr/bin/env python3
"""機械検証。ジェネレータとは独立に params から正解を再計算する。
使い方: python3 scripts/verify.py [--no-stress] [--no-write]
"""
import json, os, re, subprocess, sys, tempfile, itertools
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from math import ceil, factorial

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = json.load(open(f'{ROOT}/docs/exam_spec.json', encoding='utf8'))
CATS = {c['id']: c for c in SPEC['categories']}
F = lambda x: Fr(str(x))
NUM = re.compile(r'-?\d+(?:\.\d+)?(?:/\d+)?')


def parse(t):
    m = NUM.search(str(t).replace(',', ''))
    if not m:
        return None
    s = m.group(0)
    return Fr(int(s.split('/')[0]), int(s.split('/')[1])) if '/' in s else Fr(s)


S = {}  # (category, pattern) -> solver(params) -> ('num', Fr) | ('idx', i, text)
def reg(cat, pat):
    def d(f):
        S[(cat, pat)] = f
        return f
    return d
N = lambda v: ('num', Fr(v))

# ---- arithmetic ----
@reg('arithmetic', 'calc_mixed')
def _(p):
    a, b, c, e = (F(p[k]) for k in 'abce')
    return N([a + b * c - e, a * b - c * e, (a - b) * c + e][p['form']])
@reg('arithmetic', 'decimal')
def _(p):
    A, B, C = F(p['A']), F(p['B']), F(p['C'])
    return N([(A + B) * C, A * B + C, A * B - C][p['form']])
@reg('arithmetic', 'fraction')
def _(p):
    f = [Fr(x, y) for x, y in p['f']]
    return N([lambda: f[0] + f[1], lambda: f[0] + f[1] - f[2], lambda: f[0] * f[1] + f[2]][p['form']]())
S[('arithmetic', 'inverse_a')] = lambda p: N(F(p['c']) / F(p['b']) - F(p['a']))
S[('arithmetic', 'inverse_b')] = lambda p: N((F(p['c']) + F(p['b'])) * F(p['a']))
S[('arithmetic', 'inverse_c')] = lambda p: N((F(p['e']) - F(p['c'])) * F(p['b']) + F(p['a']))

# ---- ratio ----
S[('ratio_percentage', 'part_of_whole')] = lambda p: N(F(p['N']) * F(p['p']) / 100)
S[('ratio_percentage', 'ratio_split')] = lambda p: N(Fr(p['T'] * p['parts'][p['idx']], sum(p['parts'])))
S[('ratio_percentage', 'change_rate')] = lambda p: N(Fr(p['N'] * (100 + p['x']) * (100 - p['y']), 10000))
S[('ratio_percentage', 'change_reverse')] = lambda p: N(Fr(p['V'] * 10000, (100 + p['x']) * (100 - p['y'])))
S[('ratio_percentage', 'ratio_of_ratio')] = lambda p: N(Fr(p['N'] * p['p'] * p['q'], 10000))
S[('ratio_percentage', 'percent_of')] = lambda p: N(Fr(p['a'] * 100, p['b']))

# ---- speed ----
S[('speed_distance_time', 'distance')] = lambda p: N(Fr(p['v'] * p['t'], 60))
@reg('speed_distance_time', 'unit_conv')
def _(p):
    k = p['kind']
    return N(F(p['km']) * 1000 / p['t'] if k == 0 else Fr(p['v'] * 1000, 60) if k == 1 else Fr(p['v'] * p['t'] * 5, 18))
S[('speed_distance_time', 'meet')] = lambda p: N(Fr(p['D'], p['a'] + p['b']))
S[('speed_distance_time', 'chase')] = lambda p: N(Fr(p['D'] if p['kind'] == 0 else p['a'] * p['t0'], p['b'] - p['a']))
S[('speed_distance_time', 'round_trip')] = lambda p: N(2 / (Fr(1, p['v1']) + Fr(1, p['v2'])))
S[('speed_distance_time', 'train_bridge')] = lambda p: N((p['L'] + p['B']) / (Fr(p['v'] * 1000, 3600)))
S[('speed_distance_time', 'train_pass')] = lambda p: N(Fr(p['L1'] + p['L2'], p['s1'] + p['s2'] if p['kind'] == 0 else p['s1'] - p['s2']))

# ---- profit ----
sp = lambda C, x, y: Fr(C * (10 + x) * (10 - y), 100)
S[('profit_loss', 'selling_price')] = lambda p: N(sp(p['C'], p['x'], p['y']))
S[('profit_loss', 'profit_amount')] = lambda p: N(sp(p['C'], p['x'], p['y']) - p['C'])
S[('profit_loss', 'find_cost')] = lambda p: N(Fr(p['P'] * 100, (10 + p['x']) * (10 - p['y']) - 100))
S[('profit_loss', 'multi_sale')] = lambda p: N(p['m'] * Fr(p['C'] * (10 + p['x']), 10) + (p['n'] - p['m']) * sp(p['C'], p['x'], p['y']) - p['n'] * p['C'])
S[('profit_loss', 'find_discount')] = lambda p: N(10 - Fr(p['S'] * 100, p['C'] * (10 + p['x'])))

# ---- probability (全数列挙) ----
def frac_of(it, pred):
    tot = cnt = 0
    for s in it:
        tot += 1
        cnt += bool(pred(s))
    return N(Fr(cnt, tot))
@reg('probability', 'dice_sum')
def _(p):
    k, op = p['k'], p['op']
    return frac_of(itertools.product(range(1, 7), repeat=p['dice']), lambda s: {'eq': sum(s) == k, 'ge': sum(s) >= k, 'le': sum(s) <= k}[op])
@reg('probability', 'dice_product')
def _(p):
    k = p['k']
    return frac_of(itertools.product(range(1, 7), repeat=2), lambda s: (s[0] * s[1]) % k == 0 if p['op'] == 'mult' else s[0] * s[1] >= k)
@reg('probability', 'balls')
def _(p):
    balls = ['R'] * p['red'] + ['W'] * p['white'] + ['B'] * p['blue']
    it = itertools.product(range(len(balls)), repeat=p['n']) if p['replace'] else itertools.permutations(range(len(balls)), p['n'])
    def ev(s):
        c = [balls[i] for i in s]
        e = p['event']
        return {'all_red': all(x == 'R' for x in c), 'same': len(set(c)) == 1, 'diff': c[0] != c[1], 'one_red': c.count('R') == 1}[e]
    return frac_of(it, ev)
@reg('probability', 'at_least_once')
def _(p):
    if p['kind'] == 'coin':
        return frac_of(itertools.product([0, 1], repeat=p['n']), lambda s: 1 in s)
    return frac_of(itertools.product(range(1, 7), repeat=p['n']), lambda s: p['face'] in s)
@reg('probability', 'lottery')
def _(p):
    a = p['a']
    ev = {'both_hit': lambda s: s[0] < a and s[1] < a, 'at_least_one': lambda s: s[0] < a or s[1] < a,
          'only_B': lambda s: s[0] >= a and s[1] < a, 'second_hit': lambda s: s[1] < a}[p['event']]
    return frac_of(itertools.permutations(range(p['N']), 2), ev)

# ---- combinations (総当たり) ----
cnt = lambda it: sum(1 for _ in it)
S[('combinations', 'perm')] = lambda p: N(cnt(itertools.permutations(range(p['n']), p['k'])))
S[('combinations', 'comb')] = lambda p: N(cnt(itertools.combinations(range(p['n']), p['k'])))
S[('combinations', 'comb_gender')] = lambda p: N(cnt(itertools.combinations(range(p['m']), p['a'])) * cnt(itertools.combinations(range(p['w']), p['b'])))
@reg('combinations', 'circular')
def _(p):
    seen = set()
    for s in itertools.permutations(range(p['n'])):
        i = s.index(0)
        seen.add(s[i:] + s[:i])
    return N(len(seen))
S[('combinations', 'multiset_perm')] = lambda p: N(len(set(itertools.permutations(p['word']))))
def _adj(p, want):
    return N(sum(1 for s in itertools.permutations(range(p['n'])) if (abs(s.index(0) - s.index(1)) == 1) == want))
S[('combinations', 'adjacent')] = lambda p: _adj(p, True)
S[('combinations', 'not_adjacent')] = lambda p: _adj(p, False)
S[('combinations', 'include_person')] = lambda p: N(sum(1 for c in itertools.combinations(range(p['n']), p['k']) if 0 in c))

# ---- inference (全順列列挙) ----
def holds(c, pos):
    t = c[0]
    if t == 'before': return pos[c[1]] < pos[c[2]]
    if t == 'right_after': return pos[c[1]] - pos[c[2]] == 1
    if t == 'between': return abs(pos[c[1]] - pos[c[2]]) - 1 == c[3]
    if t == 'pos': return pos[c[1]] == c[2]
    if t == 'not_pos': return pos[c[1]] != c[2]
    if t == 'adj': return abs(pos[c[1]] - pos[c[2]]) == 1
    raise ValueError(t)
def ctext(c):
    return {'before': f'{c[1]}は{c[2]}より先にゴールした', 'right_after': f'{c[1]}は{c[2]}の直後にゴールした',
            'between': f'{c[1]}と{c[2]}の間にちょうど{c[3] if len(c) > 3 else 0}人がゴールした', 'pos': f'{c[1]}は{c[2]}番目にゴールした',
            'not_pos': f'{c[1]}は{c[2]}番目にゴールしていない', 'adj': f'{c[1]}と{c[2]}は連続してゴールした'}[c[0]]
def consistent(names, conds):
    out = []
    for o in itertools.permutations(names):
        pos = {n: i + 1 for i, n in enumerate(o)}
        if all(holds(c, pos) for c in conds):
            out.append(pos)
    return out
@reg('inference', 'order_pos_of')
def _(p):
    cs = consistent(p['names'], p['conds'])
    assert len(cs) == 1, f'解が{len(cs)}通り'
    return N(cs[0][p['who']])
@reg('inference', 'order_who_at')
def _(p):
    cs = consistent(p['names'], p['conds'])
    assert len(cs) == 1, f'解が{len(cs)}通り'
    w = [n for n, i in cs[0].items() if i == p['p']][0]
    return ('idx', p['names'].index(w), w)
def _cert(p, mode):
    cs = consistent(p['names'], p['conds'])
    assert len(cs) >= 2
    hit = []
    for i, c in enumerate(p['stmts']):
        k = sum(1 for pos in cs if holds(c, pos))
        if (mode == 'true' and k == len(cs)) or (mode == 'false' and k == 0):
            hit.append(i)
    assert len(hit) == 1, f'条件に合う選択肢が{len(hit)}個'
    return ('idx', hit[0], ctext(p['stmts'][hit[0]]))
S[('inference', 'certain_true')] = lambda p: _cert(p, 'true')
S[('inference', 'certain_false')] = lambda p: _cert(p, 'false')

# ---- table_graph ----
S[('table_graph', 'share')] = lambda p: N(Fr(p['values'][p['row']][p['col']] * 100, sum(r[p['col']] for r in p['values'])))
S[('table_graph', 'growth')] = lambda p: N(Fr((p['values'][p['row']][p['col']] - p['values'][p['row']][p['col'] - 1]) * 100, p['values'][p['row']][p['col'] - 1]))
@reg('table_graph', 'argmax')
def _(p):
    j, V = p['col'], p['values']
    sc = [Fr(v[j] - v[j - 1], v[j - 1]) if p['kind'] == 'rate' else Fr(v[j] - v[j - 1]) for v in V]
    m = max(sc)
    assert sc.count(m) == 1, '最大値が同点'
    i = sc.index(m)
    return ('idx', i, p['rows'][i])
def stext(s, rows, cols):
    return {'gt': lambda: f'{rows[s[1]]}の{cols[s[3]]}は、{rows[s[2]]}の{cols[s[3]]}より大きい', 'inc_all': lambda: f'{rows[s[1]]}は、表の期間を通じて毎年度増加している',
            'total_gt': lambda: f'全区分の合計は、{cols[s[1]]}の方が{cols[s[2]]}より大きい', 'max_item': lambda: f'{cols[s[1]]}で最も大きいのは{rows[s[2]]}である',
            'double': lambda: f'{rows[s[1]]}の{cols[s[3]]}は、{cols[s[2]]}の2倍以上である'}[s[0]]()
def strue(s, V):
    t = s[0]
    if t == 'gt': return V[s[1]][s[3]] > V[s[2]][s[3]]
    if t == 'inc_all': return all(V[s[1]][j] > V[s[1]][j - 1] for j in range(1, len(V[s[1]])))
    if t == 'total_gt': return sum(r[s[1]] for r in V) > sum(r[s[2]] for r in V)
    if t == 'max_item': return all(V[s[2]][s[1]] > V[i][s[1]] for i in range(len(V)) if i != s[2])
    if t == 'double': return V[s[1]][s[3]] >= 2 * V[s[1]][s[2]]
@reg('table_graph', 'statement')
def _(p):
    hit = [i for i, s in enumerate(p['stmts']) if strue(s, p['values'])]
    assert len(hit) == 1, f'正しい記述が{len(hit)}個'
    return ('idx', hit[0], stext(p['stmts'][hit[0]], p['rows'], p['cols']))

# ---- sets ----
S[('sets', 'two_both')] = lambda p: N(p['a'] + p['b'] - (p['N'] - p['w']))
S[('sets', 'two_neither')] = lambda p: N(p['N'] - (p['a'] + p['b'] - p['z']))
S[('sets', 'two_only')] = lambda p: N(p['a'] - (p['a'] + p['b'] - (p['N'] - p['w'])))
@reg('sets', 'three')
def _(p):
    A, B, C, AB, BC, CA, T = (p[k] for k in ('A', 'B', 'C', 'AB', 'BC', 'CA', 'ABC'))
    only = (A - AB - CA + T) + (B - AB - BC + T) + (C - BC - CA + T)
    union = only + (AB - T) + (BC - T) + (CA - T) + T
    return N({'union': union, 'neither': p['N'] - union, 'exactly_one': only}[p['kind']])
for k in ('union', 'neither', 'exactly_one'):
    S[('sets', 'three_' + k)] = S[('sets', 'three')]

# ---- work_rate ----
S[('work_rate', 'joint')] = lambda p: N(1 / sum(Fr(1, x) for x in p['days']))
S[('work_rate', 'handoff')] = lambda p: N((1 - Fr(p['p'], p['x'])) * p['y'])
S[('work_rate', 'tank')] = lambda p: N(1 / (Fr(1, p['x']) - Fr(1, p['y'])))
S[('work_rate', 'end_day')] = lambda p: N(ceil(1 / (Fr(1, p['x']) + Fr(1, p['y']))))

# ---- concentration ----
S[('concentration', 'mix')] = lambda p: N(Fr(p['a'] * p['p'] + p['b'] * p['q'], p['a'] + p['b']))
S[('concentration', 'add_water')] = lambda p: N(Fr(p['a'] * p['p'], p['a'] + p['w']))
S[('concentration', 'evaporate')] = lambda p: N(Fr(p['a'] * p['p'], p['a'] - p['w']))
S[('concentration', 'target_water')] = lambda p: N(Fr(p['a'] * p['p'], p['q']) - p['a'])
S[('concentration', 'target_mix')] = lambda p: N(Fr(p['a'] * (p['t'] - p['p']), p['q'] - p['t']))

# ======================= 検証本体 =======================
REQ = ['id', 'category', 'section', 'difficulty', 'est_time_sec', 'question', 'choices', 'answer', 'explanation', 'basis']
SKIP_KEYS = {'form', 'kind', 'idx', 'row', 'col', 'replace', 'face', 'ask', 'p', 'mode', 'stmts', 'event', 'op', 'who', 'pattern'}


def nums_in(v, out):
    if isinstance(v, bool) or v is None:
        return
    if isinstance(v, (int, float)):
        out.append(v)
    elif isinstance(v, list):
        for x in v:
            nums_in(x, out)
    elif isinstance(v, dict):
        for k, x in v.items():
            if k not in SKIP_KEYS:
                nums_in(x, out)


# 正当な畳語（反復検査の対象外）。言語問題の語彙問題に現れるもの
REPEAT_OK = ('一つ一つ', 'とげとげ', 'よそよそ', 'たまたま', 'しばしば', 'もともと', 'ますます', 'それぞれ', 'いろいろ', 'ときどき', 'ばらばら')
BAD_TOKENS = ('undefined', 'NaN', 'null', '[object')
REPEAT = re.compile(r'([^\W\d_A-Za-z]{2,6}?)\1')  # 日本語2〜6文字の連続反復（例：であるである）


def check_text(q):
    """文言の機械検査：連続反復・未定義値の混入・空の選択肢/解説。"""
    r = []
    parts = [('問題文', q.get('question')), ('解説', q.get('explanation')), ('長文', q.get('passage'))] + [(f'選択肢{i + 1}', c) for i, c in enumerate(q.get('choices') or [])]
    for name, t in parts:
        if t is None:
            continue
        if not isinstance(t, str):
            r.append(f'文言:{name}が文字列でない')
            continue
        if name.startswith('選択肢') and not t.strip():
            r.append(f'文言:{name}が空')
        for b in BAD_TOKENS:
            if b in t:
                r.append(f'文言:{name}に{b}')
        tt = t
        for w in REPEAT_OK:
            tt = tt.replace(w, '')
        m = REPEAT.search(tt)
        if m:
            r.append(f'文言:{name}に連続反復「{m.group(0)}」')
    if not str(q.get('explanation') or '').strip():
        r.append('文言:解説が空')
    return r


def check_struct(q):
    r = []
    for k in REQ:
        if k not in q or q[k] in (None, '', []):
            r.append(f'必須欠落:{k}')
    if r:
        return r
    cat = CATS.get(q['category'])
    if not cat:
        return ['カテゴリ不明']
    if cat['section'] != q['section']:
        r.append('section不一致')
    if q['difficulty'] not in ('easy', 'normal', 'hard'):
        r.append('difficulty不正')
    ch = q['choices']
    if not isinstance(ch, list) or not all(isinstance(c, str) and c.strip() for c in ch) or not 4 <= len(ch) <= 5:
        r.append('選択肢形式不正')
        return r
    if len(set(ch)) != len(ch):
        r.append('選択肢重複')
    if not isinstance(q['answer'], int) or isinstance(q['answer'], bool) or not 0 <= q['answer'] < len(ch):
        r.append('answer範囲外')
    if ('passage' in q) != ('passage_id' in q):
        r.append('passage/passage_id不整合')
    if q['category'] == 'reading_comprehension' and not q.get('passage'):
        r.append('長文本文なし')
    return r + check_text(q)


def check_program(q):
    r = []
    p = q.get('params')
    if not isinstance(p, dict) or 'pattern' not in p or 'answer_value' not in q:
        return ['params/answer_value欠落']
    fn = S.get((q['category'], p['pattern']))
    if not fn:
        return ['解法未実装']
    try:
        res = fn(p)
    except AssertionError as e:
        return [f'条件不成立:{e}']
    except Exception as e:
        return [f'解法エラー:{type(e).__name__}']
    ch, a = q['choices'], q['answer']
    if res[0] == 'num':
        e = res[1]
        av = q['answer_value']
        if not isinstance(av, (int, float)) or abs(float(e) - av) > 1e-9 * max(1, abs(float(e))):
            r.append(f'answer_value不一致(期待{float(e):.6g},実{av})')
        hits = [i for i, c in enumerate(ch) if parse(c) == e]
        if len(hits) != 1:
            r.append(f'正解数{len(hits)}(期待値{e})')
        elif hits[0] != a:
            r.append('正解インデックス不一致')
        txt = ch[a].replace(',', '')
        m = NUM.search(txt)
        if m and m.group(0) not in q['explanation'].replace(',', ''):
            r.append('解説に正解値なし')
    else:
        _, idx, text = res
        if q['answer_value'] != idx:
            r.append('answer_value不一致(idx)')
        hits = [i for i, c in enumerate(ch) if c == text]
        if hits != [a]:
            r.append(f'正解数{len(hits)}/index不一致')
        if text not in q['explanation']:
            r.append('解説に正解なし')
    # params と問題文の整合（数値が本文・表・解説に現れるか）
    blob = (q['question'] + json.dumps(q.get('table', {}), ensure_ascii=False) + q['explanation']).replace(',', '')
    ns = []
    nums_in(p, ns)
    for v in ns:
        if v and abs(v) >= 2 and str(v) not in blob and not (isinstance(v, float) and v == int(v) and str(int(v)) in blob):
            r.append(f'paramsが本文に無い:{v}')
            break
    if 'table' in q:
        t = q['table']
        if t.get('headers') != ['区分'] + p['cols'] or t.get('rows') != [[n] + v for n, v in zip(p['rows'], p['values'])]:
            r.append('表とparams不一致')
    return r


def run(qs, dedupe, kind):
    """qs: 問題リスト。returns {id: [reasons]}"""
    bad = {}
    ids, texts = Counter(q.get('id') for q in qs), Counter()
    for q in qs:
        texts[(q.get('passage_id'), q.get('question'), json.dumps(q.get('table'), ensure_ascii=False))] += 1
    for q in qs:
        r = check_struct(q)
        if kind == 'program':
            if CATS.get(q.get('category'), {}).get('generation') != 'program':
                r.append('program以外のカテゴリ')
            elif not r:
                r += check_program(q)
        elif CATS.get(q.get('category'), {}).get('generation') != 'handwritten':
            r.append('handwritten以外のカテゴリ')
        if ids[q.get('id')] > 1:
            r.append('ID重複')
        if dedupe and texts[(q.get('passage_id'), q.get('question'), json.dumps(q.get('table'), ensure_ascii=False))] > 1:
            r.append('問題文重複')
        if r:
            bad[id(q)] = r
    return bad


def main():
    stress = '--no-stress' not in sys.argv
    db_path, vb_path = f'{ROOT}/data/nonverbal.json', f'{ROOT}/data/verbal.json'
    db = json.load(open(db_path, encoding='utf8'))
    verbal = []
    if os.path.exists(vb_path):
        try:
            verbal = json.load(open(vb_path, encoding='utf8')) or []
        except Exception as e:
            print('verbal.json読込失敗', e)
    # 同一IDが両ファイルにまたがる場合も検出
    bad = run(db, True, 'program')
    vbad = run(verbal, True, 'hand') if verbal else {}
    cross = set(q['id'] for q in db) & set(q.get('id') for q in verbal)
    stat = defaultdict(lambda: Counter())
    reasons = Counter()
    for q in db:
        s = stat[q['category']]
        s['gen'] += 1
        if id(q) in bad:
            s['fail'] += 1
            for x in bad[id(q)]:
                reasons[re.sub(r'\(.*|:.*', '', x)] += 1
    kept = [q for q in db if id(q) not in bad]
    if bad and '--no-write' not in sys.argv:
        json.dump(kept, open(db_path, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    vstat = defaultdict(Counter)
    for q in verbal:
        s = vstat[q.get('category', '?')]
        s['gen'] += 1
        if id(q) in vbad or q.get('id') in cross:
            s['fail'] += 1
            for x in vbad.get(id(q), ['ID重複(両DB)']):
                reasons['[言語]' + re.sub(r'\(.*|:.*', '', x)] += 1
    sstat = defaultdict(Counter)
    sreasons = Counter()
    examples = {}
    if stress:
        tmp = tempfile.mktemp(suffix='.json')
        subprocess.check_call(['node', f'{ROOT}/scripts/stress.js', tmp, '1000'])
        sq = json.load(open(tmp, encoding='utf8'))
        os.remove(tmp)
        sb = run(sq, False, 'program')
        for q in sq:
            s = sstat[q['category']]
            s['gen'] += 1
            if id(q) in sb:
                s['fail'] += 1
                for x in sb[id(q)]:
                    k = re.sub(r'\(.*|:.*', '', x)
                    sreasons[k] += 1
                    examples.setdefault(k, f"{q['id']} {x}")
    write_report(stat, vstat, sstat, reasons, sreasons, examples, len(db), len(kept), stress)
    tf = sum(s['fail'] for s in stat.values()) + sum(s['fail'] for s in vstat.values())
    sf = sum(s['fail'] for s in sstat.values())
    print(f'DB: {len(db)}問 検証 {len(kept)}問 不合格 {len(db) - len(kept)}問 / 言語 {len(verbal)}問 不合格 {sum(s["fail"] for s in vstat.values())} / stress {sum(s["gen"] for s in sstat.values())}問 不合格 {sf}')
    return 1 if (tf or sf) else 0


def write_report(stat, vstat, sstat, reasons, sreasons, ex, n_db, n_ok, stress):
    L = ['# 検証レポート（scripts/verify.py）', '',
         'ジェネレータとは独立の解法（fractions・全数列挙・総当たり）で params から正解を再計算し、answer_value と正解選択肢を照合。', '',
         '| カテゴリ | 目標 | 生成 | 検証OK | 不合格 | stress生成 | stress不合格 |', '|---|---|---|---|---|---|---|']
    for cid, c in CATS.items():
        if c['generation'] != 'program':
            continue
        s, t = stat.get(cid, Counter()), sstat.get(cid, Counter())
        L.append(f"| {cid} | {c['target_count']} | {s['gen']} | {s['gen'] - s['fail']} | {s['fail']} | {t['gen'] if stress else '-'} | {t['fail'] if stress else '-'} |")
    tg, tf = sum(s['gen'] for s in stat.values()), sum(s['fail'] for s in stat.values())
    L.append(f"| 合計 | 200 | {tg} | {tg - tf} | {tf} | {sum(s['gen'] for s in sstat.values()) if stress else '-'} | {sum(s['fail'] for s in sstat.values()) if stress else '-'} |")
    L += ['', '## 言語（handwritten・構造検査のみ）']
    if vstat:
        L.append('| カテゴリ | 問題数 | 不合格 |\n|---|---|---|')
        for cid, s in sorted(vstat.items()):
            L.append(f"| {cid} | {s['gen']} | {s['fail']} |")
    else:
        L.append('data/verbal.json なし／空（0問）。作成後に再実行すること。')
    L += ['', '## 検査項目と除外理由']
    L.append('検査：選択肢重複なし／正解ちょうど1つ／answer範囲／必須フィールド／カテゴリID／ID重複／問題文重複(DBのみ)／paramsと本文の数値整合。')
    L.append(f'静的DB：{n_db}問を検査し、不合格{n_db - n_ok}問を除外（残り{n_ok}問）。' + ('除外理由：' + '、'.join(f'{k}×{v}' for k, v in reasons.items()) if reasons else '除外理由：なし。'))
    if stress:
        L.append('stress（各カテゴリ1000問、問題文の重複検査は除外）：' + ('不合格理由：' + '、'.join(f'{k}×{v}（例 {ex[k]}）' for k, v in sreasons.items()) if sreasons else '不合格なし。'))
    L += ['', '## 備考', '- 目標数に満たないカテゴリがある場合は、不合格除外またはパターン空間の不足による（ジェネレータを修正して再生成）。',
          '- 手順：node scripts/gen_db.js → python3 scripts/verify.py（stressを含む）。']
    open(f'{ROOT}/docs/verification_report.md', 'w', encoding='utf8').write('\n'.join(L[:50]) + '\n')


if __name__ == '__main__':
    sys.exit(main())

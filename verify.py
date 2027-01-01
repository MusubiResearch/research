"""Recalculate the results from the public CSVs. Run from the repository root."""
import csv
import re
from pathlib import Path
from statistics import median

root = Path('studies/blood')
with (root / 'minutes.csv').open() as f:
    minutes = list(csv.DictReader(f))
with (root / 'contention.csv').open() as f:
    pairs = list(csv.DictReader(f))
source = Path('film/main.blood').read_text()
assert len(minutes) == 120 and len(pairs) == 32
total = 0
for key, batches, growth, slowdown in [('A',322349,2276,79.1), ('B',303562,28,66.9)]:
    rows = [r for r in minutes if r['system'] == key]
    assert [int(r['minute']) for r in rows] == list(range(1,61))
    counts = [int(r[k]) for r in rows for k in ('small_batches','large_batches')]
    assert min(counts) > 0 and sum(counts) == batches
    total += sum(counts)
    rss = [int(r['idle_rss_kib']) for r in rows]
    assert rss[-1] - rss[0] == growth
    if key == 'A':
        assert rss.index(max(rss)) == 42 and rss[-1] - 26632 == 2156
    chart = re.search(r'let '+key.lower()+r': Vec<u64> = \[([0-9, ]+)\]',source)
    assert list(map(int,chart[1].split(','))) == rss
    sample = [r for r in pairs if r['system'] == key]
    assert {(int(r['series']),int(r['round'])) for r in sample} == {(i,j) for i in (1,2) for j in range(1,9)}
    deltas = [100*(float(r['two_cores_ms'])/float(r['four_cores_ms'])-1) for r in sample]
    assert min(deltas) > 0 and round(median(deltas),1) == slowdown
    print(key, batches, growth, slowdown)
assert total == 625911

extended = Path('kin-film/main.blood').read_text()
for key in 'AB':
    observations = [int(r['idle_rss_kib']) for r in minutes if r['system']==key]
    assert f'let {key.lower()}: Vec<u64> = {observations}' in extended
bars = [round(200*(float(r['two_cores_ms'])/float(r['four_cores_ms'])-1)) for r in pairs]
assert f'let times: Vec<u64> = {bars}' in extended
assert round(100*2156/2276,1)==94.7

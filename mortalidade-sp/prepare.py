"""Stage the mortality tables listed in the December Dataverse delivery."""

import argparse
import csv
import hashlib
import shutil
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('cidados', type=Path, help='Root of the Cidados OneDrive workspace')
CIDADOS = parser.parse_args().cidados
ROOT = CIDADOS / 'datasets/dataverse/sp-mortalidade-distritos'
DELIVERY = CIDADOS / 'dataverse/entregas/2026-12/file_comparison.csv'
HERE = Path(__file__).resolve().parent
ASSETS = HERE / 'assets'
FAMILIES = ('serie_temporal_distrito/', 'recorte_2019/', 'tendencia_risco_relativo/', 'mortalidade_materna/')

with DELIVERY.open(newline='') as stream:
    expected = {
        row['local_filename']: row['local_md5']
        for row in csv.DictReader(stream)
        if row['doi'] == '10.60873/FK2/CDXI9B'
    }
paths = sorted(path for path in expected if path.startswith(FAMILIES))
if len(paths) != 30:
    raise ValueError(f'Expected 30 table files, found {len(paths)}')
paths.extend(('Documentacao.xlsx', 'README.txt'))
for source_path in paths:
    checksum = hashlib.md5((ROOT / source_path).read_bytes()).hexdigest()
    if checksum != expected[source_path]:
        raise ValueError(f'Delivery checksum differs for {source_path}')

ASSETS.mkdir(exist_ok=True)
rows = []
for source_path in paths:
    source = ROOT / source_path
    assert source.is_file(), source
    asset = source_path.replace('/', '__')
    target = ASSETS / asset
    shutil.copyfile(source, target)
    checksum = hashlib.sha256(target.read_bytes()).hexdigest()
    assert checksum == hashlib.sha256(source.read_bytes()).hexdigest()
    rows.append((asset, source_path, target.stat().st_size, checksum))

assert len({row[0] for row in rows}) == len(rows)
with (HERE / 'manifest.csv').open('w', newline='') as stream:
    writer = csv.writer(stream, lineterminator='\n')
    writer.writerow(('asset', 'source_path', 'bytes', 'sha256'))
    writer.writerows(rows)
print(f'Staged {len(rows)} verified table assets, {sum(row[2] for row in rows)} bytes')

import sys
from pathlib import Path

# Add parent directory to path so we can import helpers
sys.path.insert(0, str(Path(__file__).parent.parent))

from helpers.csv_utils import summarize_csv_bytes


def test_empty_bytes():
    summary = summarize_csv_bytes(b'')
    assert summary['row_count'] == 0


def test_simple_csv():
    csv = b"id,amount\n1,10\n2,30\n3,60\n"
    summary = summarize_csv_bytes(csv)
    assert summary['row_count'] == 3
    assert 'amount' in summary['columns']
    assert summary['numeric']['amount']['sum'] == 100.0

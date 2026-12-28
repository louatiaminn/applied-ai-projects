from app import analyse

def test_sample_scores():
    r=analyse('Material quantity tolerance lead time quote requested.')
    assert r.score > 0.5
    assert r.evidence

def test_empty_flags():
    r=analyse('')
    assert 'empty_input' in r.flags
    assert r.score == 0

from app import analyse

def test_sample_scores():
    r=analyse('Scope 1 carbon fell, scope 2 renewable energy rose, governance and water disclosed.')
    assert r.score > 0.5
    assert r.evidence

def test_empty_flags():
    r=analyse('')
    assert 'empty_input' in r.flags
    assert r.score == 0

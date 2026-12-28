from app import analyse

def test_sample_scores():
    r=analyse('Consultation diagnosis treatment plan, follow-up and billing documented.')
    assert r.score > 0.5
    assert r.evidence

def test_empty_flags():
    r=analyse('')
    assert 'empty_input' in r.flags
    assert r.score == 0

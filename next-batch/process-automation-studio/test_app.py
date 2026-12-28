from app import rank_steps
def test_rank():
    r=rank_steps([{"name":"a","frequency":10,"risk":1,"effort":1},{"name":"b","frequency":1,"risk":5,"effort":5}])
    assert r[0]["name"]=="a"

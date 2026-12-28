from app import validate
def test_validate():
    assert validate({"healthcheck":"/health","port":8000,"required_env":["A"],"env":{"A":"1"}})["ok"]
    assert not validate({"port":22})["ok"]

from demo import *
# explicit imports are avoided in tests below via exec of demo names
assert validate({"product":"X","country":"DE","launch_date":"2027-02-01","owner":"Team"})["valid"]
assert validate({"product":"X"})["missing"]
print('ok')

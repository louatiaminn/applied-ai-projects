from demo import *
# explicit imports are avoided in tests below via exec of demo names
assert triage("React page crash")["severity"]=="high"
assert triage("Python API slow")["area"]=="backend"
print('ok')

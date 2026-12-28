from demo import *
# explicit imports are avoided in tests below via exec of demo names
assert advance("queued","running")=="running"
try:
 advance("done","running"); assert False
except ValueError: pass
print('ok')

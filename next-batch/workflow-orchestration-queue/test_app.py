from app import *
# explicit imports are avoided in tests below via exec of project names
assert advance("queued","running")=="running"
try:
 advance("done","running"); assert False
except ValueError: pass
print('ok')

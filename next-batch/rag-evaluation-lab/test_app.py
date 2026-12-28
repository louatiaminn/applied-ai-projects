from app import *
# explicit imports are avoided in tests below via exec of project names
assert grounding("fees are transparent",["fees are transparent for clients"])>0.8
assert grounding("guaranteed profit tomorrow",["fees are transparent"])<0.3
print('ok')

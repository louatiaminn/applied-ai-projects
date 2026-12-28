from demo import *
# explicit imports are avoided in tests below via exec of demo names
assert score({"ai_core":True,"revenue":True,"technical_founder":True})["review"]
print('ok')

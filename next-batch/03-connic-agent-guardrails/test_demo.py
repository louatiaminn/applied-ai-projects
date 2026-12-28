from demo import *
# explicit imports are avoided in tests below via exec of demo names
assert check("search",{"q":"x"})["allowed"]
assert not check("delete_db",{})["allowed"]
print('ok')

from app import *
# explicit imports are avoided in tests below via exec of project names
assert check("search",{"q":"x"})["allowed"]
assert not check("delete_db",{})["allowed"]
print('ok')

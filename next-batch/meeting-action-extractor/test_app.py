from app import *
# explicit imports are avoided in tests below via exec of project names
assert actions("Sara will send the summary")[0]["owner"]=="Sara"
print('ok')

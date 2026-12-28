from demo import *
# explicit imports are avoided in tests below via exec of demo names
assert actions("Sara will send the summary")[0]["owner"]=="Sara"
print('ok')

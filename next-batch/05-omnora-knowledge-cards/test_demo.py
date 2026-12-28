from demo import *
# explicit imports are avoided in tests below via exec of demo names
assert cards(["Expert: always check torque"])[0]["source"]=="Expert"
print('ok')

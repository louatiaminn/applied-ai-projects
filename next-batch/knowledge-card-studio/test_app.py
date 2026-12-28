from app import *
# explicit imports are avoided in tests below via exec of project names
assert cards(["Expert: always check torque"])[0]["source"]=="Expert"
print('ok')

from app import *
# explicit imports are avoided in tests below via exec of project names
assert brief([20,90,40])["signal"]=="charge_low_discharge_high"
assert brief([40,45])["signal"]=="wait"
print('ok')

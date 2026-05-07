from datetime import date

sana = date.today()         # 2026-05-07
sana_ixtiyoriy = date(2009, 6, 27)
farq = sana - sana_ixtiyoriy

print(farq)     # qancha kun o'tgani

from datetime import date

sana = date.today()     # 2026-05-07

print(sana)             # toliq sana
print(sana.day)         # sanani ozi
print(sana.month)       # oyning ozi
print(sana.year)        # yilning ozi

from datetime import time

vaqt = time(15, 10, 30, 400000)

print(vaqt)                 # vaqt toliq
print(vaqt.hour)            # soatning ozi
print(vaqt.minute)          # minutning ozi
print(vaqt.second)          # sekundning ozi
print(vaqt.microsecond)     # millisekundning ozi

from datetime import datetime

vaqt = datetime.now()       # hozirgi vaqt
bayram = datetime(2026, 5, 25)

farq = bayram - vaqt        # farqni tapadi

print(farq)



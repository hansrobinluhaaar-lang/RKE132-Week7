import datetime

now = datetime.datetime.now()

print(now)

print(now.year) #kuvab praeguse aasta (2026)
print(now.month) #kuvab praeguse kuu numbri (1-12)
print(now.day) #kuvab praeguse päeva numbri (1-31)
print(now.hour) #kuvab praeguse tunni numbri (0-23)

weekday = now.strftime("%a")
print(weekday)
n = int(input("تعداد فرایندها"))
process = []

for i in range(n):
    arrival =int(input("زمان ورود"))
    burst = int(input("زمان اجرا"))
    process.append([arrival,burst])

process.sort(key = lambda x: x[0])

start_time=0
waiting_time =[]
turnaround_time = []

for i in range(n):
    arrival,burst = process[i]
    if start_time < arrival:
        start_time = arrival
    finish = start_time + burst
    tt = finish - arrival 
    wt = tt - burst
    turnaround_time.append(tt)
    waiting_time.append(wt)
    start_time = finish
#means
average_tat = sum(turnaround_time) / n
average_wat = sum(waiting_time) /n
print(f"average of waiting time is {average_wat :.2f}" )
print(f"average turnaoundtine is {average_tat :.2f}")



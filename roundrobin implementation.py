class rr:
    def __init__(self):
        self.number = int(input("number of processes: "))
        self.quantom = int(input("the value of quantum time: "))
        self.que = []

    def waiting_time(self):
        burst_list = []  # برای ذخیره burst اصلی جهت محاسبه صحیح زمان انتظار

        for i in range(self.number):
            burst = int(input(f"burst time of process {i+1}: "))
            arrival = int(input(f"arrival time of process {i+1}: "))
            self.que.append([arrival, burst])
            burst_list.append(burst)

        self.que.sort(key=lambda x: x[0])
        start_time = 0
        end_time = []

        # اصلاح حلقه while
        while len(self.que) != 0:
            arrival, burst = self.que.pop(0)

            if burst <= self.quantom:
                start_time += burst
                end_time.append([start_time, arrival])
            else:
                burst -= self.quantom
                start_time += self.quantom
                self.que.append([arrival, burst])

        # محاسبه turnaround time
        tt = []
        for i in range(len(end_time)):
            finish = end_time[i][0] - end_time[i][1]
            tt.append(finish)

        # محاسبه waiting time واقعی
        waiting_times = []
        for i in range(self.number):
            waiting = tt[i] - burst_list[i]
            waiting_times.append(waiting)

        avg_waiting_time = sum(waiting_times) / self.number
        print(f"\nThe average waiting time is: {avg_waiting_time}")

# اجرای برنامه
round = rr()
round.waiting_time()



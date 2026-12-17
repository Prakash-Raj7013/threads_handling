# for only one account, waiting for updating
import threading
import time

balance = 1000

# Creating a lock
lock = threading.Lock()
start = time.time()
def withdraw(amount):
    global balance

    # Only one thread can enter this block at a time
    with lock:
        print(f"Checking balance:₹{balance}")

        temp = balance
        time.sleep(1)     #Simulate Processing time

        temp = temp - amount
        balance = temp

        print(f"Withdraw ₹{amount}")
        print(f"Available balance: ₹{balance}")

t1 = threading.Thread(target=withdraw,args=(100,))
t2 = threading.Thread(target=withdraw, args=(200,))

t1.start()
t2.start()

t1.join()
t2.join()
end = time.time()
print(f"time = {end - start}")


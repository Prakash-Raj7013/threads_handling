import threading 
import time

balance = 1000
start = time.time()
def withdraw(amount):
    global balance

    print(f"Checking balance: ₹{balance}")

    #simulate some delay
    temp = balance
    time.sleep(1)

    temp = temp - amount
    balance = temp

    print(f"Withdraw ₹{amount}")
    print(f"Available balance: ₹{balance}")


t1 = threading.Thread(target=withdraw,args=(100,))
t2 = threading.Thread(target=withdraw,args=(200,))


t1.start()
t2.start()

t1.join()
t2.join()

print("\nFinal Balance:", balance)

end = time.time()

print(f"time = {end - start}")
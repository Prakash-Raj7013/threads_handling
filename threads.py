import threading
import time

def thread1():
    for i in range(5):
        print("Thread 1:", i)
        time.sleep(1)

def thread2():
    for i in range(5):
        print("Thread 2:", i)
        time.sleep(1)

t1 = threading.Thread(target=thread1)
t2 = threading.Thread(target=thread2)

t1.start()
t2.start()

t1.join()
t2.join()

print("Both threads have finished.")
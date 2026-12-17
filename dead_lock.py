import threading
import time

lock1 = threading.Lock()
lock2 = threading.Lock()

def thread1():
    with lock1:
        print("Thread 1 got Lock 1")
        time.sleep(1)

        with lock2:
            print("Thread 1 waiting for lock 2 ")

def thread2():
    with lock2:
        print("Thread 2 got Lock 2")
        time.sleep(1)

        with lock1:
            print("Thread 2 is waitng for lock1")


t1 = threading.Thread(target=thread1)
t2 = threading.Thread(target=thread2)

t1.start()
t2.start()

t1.join()
t2.join()
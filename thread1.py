import threading
import time

def worker(name, count):
    for i in range(count):
        print(f"Worker {name} running {i+1}")
        time.sleep(0.5)

t1 = threading.Thread(target=worker, args=("One", 5))
t2 = threading.Thread(target=worker, args=("Two", 5))

t1.start()
t2.start()

t1.join()
t2.join()

print("All workers done!")

# learning multithreading to ensure I can probe multiple ports at once
# time.sleep allows a programmer to establish concurrency since t1 would run first making the two threads seem sequential and they're concurrent
# import threading
# import time

# def square(num):
#     print(f"Square:{num*num}")
#     time.sleep(1)

# def cube(num):
#     print(f"Cube:{num*num*num}")
#     time.sleep(1)

# t1=threading.Thread(target=square,args=(4,))
# t2=threading.Thread(target=cube,args=(4,))

# t1.start()
# t2.start()
# t1.join()
# t2.join()

# print("Done!")

# ThreadPoolExecutor(Simpler Thread Management)
from concurrent.futures import ThreadPoolExecutor
def worker(task):
    print(f"Task {task} is running")
# creating a thread pool with 2 workers
with ThreadPoolExecutor(max_workers=2) as executor:
# submit two tasks in parallel
  executor.submit(worker,1)
  executor.submit(worker,2)

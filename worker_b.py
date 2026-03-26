import time
import random

def run_worker_b():
    name = "Worker B"
    print(f"[{name}] Started.")
    
    total_tasks = random.randint(3, 10)
    print(f"[{name}] I randomly have {total_tasks} tasks to complete.")
    
    for i in range(1, total_tasks + 1):
        print(f"[{name}] Working on task {i}/{total_tasks}...")
        time.sleep(1)
            
    print(f"[{name}] I FINISHED! 🏆")

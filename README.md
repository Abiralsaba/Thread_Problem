# Python Multiprocessing: First to Finish Wins

This repository demonstrates a specific pattern in concurrent execution: **Running multiple unmodified Python functions in parallel, where the first one to finish immediately triggers the forceful termination of all others.**

## The Problem
You have multiple independent workers (e.g., `run_worker_a` and `run_worker_b`) and you want to race them in parallel. If *any* of them finishes, you want all the others to stop immediately.

**Constraints:**
1. You **do not want to modify** the internal code of the workers (e.g., passing and checking a `threading.Event()` inside every inner loop).
2. The remaining "losing" workers must be killed **instantly**, not allowed to run silently in the background.
3. The main program must continue executing subsequent serial steps after the parallel workers are handled.

## The Solution

In Python, you cannot forcefully kill a `threading.Thread` from the outside. If you use threads, the only safe way to stop them is to politely ask them to stop by checking a shared flag inside their loops.

To achieve instantaneous, non-cooperative termination from the parent, we must use the `multiprocessing` module instead. 

By running each worker in its own `multiprocessing.Process`, the main program can independently monitor them and use the `.terminate()` method to forcefully kill the losing processes at the exact OS level the moment a winner finishes.

### Architecture Flow

```text
Main Thread
   │
   ├─ Step 1 & 2 (Serial execution)
   │
   ├─ Launch multiprocessing.Process for Worker A
   ├─ Launch multiprocessing.Process for Worker B
   │
   ├─ Monitor loop over p.is_alive()
   │
   ├─ First process finishes! 🏆
   ├─ Call .terminate() on the remaining processes (Force Kill) 🛑
   │
   └─ Step 5, 6, & 7 (Resume serial execution seamlessly)
```

## How to Run

1. Clone the repository.
2. Run the main script:
   ```bash
   python3 main.py
   ```

### Expected Output Example

You will see serial steps execute, then workers run in parallel. Because the workers in this example are assigned a random number of loop iterations, the winner changes on every run. 

```text
[Step 1] Initializing system...
[Step 2] Loading configuration...

[Main] Starting processes...
[Worker A] Started.
[Worker A] I randomly have 9 tasks to complete.
[Worker B] Started.
[Worker B] I randomly have 5 tasks to complete.
[Worker B] Working on task 1/5...
[Worker A] Working on task 1/9...
...
[Worker B] I FINISHED! 🏆
[Worker A] Working on task 6/9...

[Main] A process has finished! Terminating the other one...
[Main] Worker B won! Force killing Worker A...
[Main] Both parallel processes are completely dead.

[Step 5] Saving results...
[Step 6] Generating report...
[Step 7] Done! Shutting down.
```

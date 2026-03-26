# Daemon Threads in Python

## What is a Daemon Thread?

A **daemon thread** is a background thread that runs behind the main program. The key rule is:

> **When the main program exits, all daemon threads are killed instantly — no questions asked.**

A **normal thread** (non-daemon) keeps the program alive until it finishes. A **daemon thread** has no such power — it dies the moment the main program is done.

## Normal Thread vs Daemon Thread

| Feature | Normal Thread | Daemon Thread |
|---|---|---|
| Keeps program alive? | ✅ Yes — program waits for it | ❌ No — program can exit anytime |
| Gets killed on exit? | ❌ No — finishes its work first | ✅ Yes — killed instantly |
| Clean shutdown? | ✅ Yes | ❌ No — just dies |
| Set with | `daemon=False` (default) | `daemon=True` |

## How to Create a Daemon Thread

```python
import threading

# Normal thread (default)
t1 = threading.Thread(target=my_function)

# Daemon thread
t2 = threading.Thread(target=my_function, daemon=True)
```

## How Our Project Uses Daemon Threads

We have two worker files (`worker_a.py` and `worker_b.py`) that contain simple functions. These functions have **no stop logic** inside them — they just do their work.

In `main.py`, we run them as **daemon threads** and use a detection loop:

```python
t1 = threading.Thread(target=run_worker_a, daemon=True)
t2 = threading.Thread(target=run_worker_b, daemon=True)

t1.start()
t2.start()

# Wait until ONE of them finishes
while t1.is_alive() and t2.is_alive():
    time.sleep(0.1)

# Main exits here → remaining daemon thread is killed
```

### Step-by-Step Flow

1. Both threads start as **daemons**
2. Main program loops, checking every 0.1 seconds: *"Are both still alive?"*
3. The moment **either thread finishes**, the `and` condition fails → loop breaks
4. Main program reaches the end and **exits**
5. Python sees only daemon threads remain → **kills them instantly**

### Why `time.sleep(0.1)`?

Without it, the while loop would run millions of times per second, wasting CPU. With `sleep(0.1)`, it checks 10 times per second — fast enough to detect a finished thread, while using almost zero CPU.

## When to Use Daemon Threads

✅ **Use daemon threads when:**
- You cannot modify the existing worker functions
- You don't need clean shutdown (no hardware, no file saving)
- You want a quick "kill all" mechanism

❌ **Don't use daemon threads when:**
- You need graceful shutdown (e.g., robotics, hardware control)
- Threads are writing to files or databases
- You need threads to finish cleanup before dying

For those cases, use `threading.Event()` with stop flags inside the worker functions instead.

## Project Structure

```
Threads/
├── main.py        # Entry point — creates daemon threads and detection loop
├── worker_a.py    # Worker A function (no stop logic)
├── worker_b.py    # Worker B function (no stop logic)
└── README.md      # This file
```

## How to Run

```bash
cd Threads
python3 main.py
```

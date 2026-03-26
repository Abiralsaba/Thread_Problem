import multiprocessing
from worker_a import run_worker_a
from worker_b import run_worker_b

# === SERIAL FUNCTIONS ===
def step_1():
    print("[Step 1] Initializing system...")

def step_2():
    print("[Step 2] Loading configuration...")

def step_5():
    print("[Step 5] Saving results...")

def step_6():
    print("[Step 6] Generating report...")

def step_7():
    print("[Step 7] Done! Shutting down.")


if __name__ == "__main__":
    # ---- SERIAL ----
    step_1()
    step_2()

    # ---- PARALLEL: Run as PROCESSES (not threads) ----
    print("\n[Main] Starting processes...")
    p1 = multiprocessing.Process(target=run_worker_a)
    p2 = multiprocessing.Process(target=run_worker_b)

    p1.start()
    p2.start()

    # Wait until ONE of them finishes
    while p1.is_alive() and p2.is_alive():
        pass  # Keep checking

    # One finished! Now KILL the other one immediately.
    print("\n[Main] A process has finished! Terminating the other one...")
    if p1.is_alive():
        print("[Main] Worker B won! Force killing Worker A...")
        p1.terminate()  # <-- Force-kills the process immediately
    elif p2.is_alive():
        print("[Main] Worker A won! Force killing Worker B...")
        p2.terminate()  # <-- Force-kills the process immediately

    # Clean up and wait for the termination to fully complete
    p1.join()
    p2.join()
    print("[Main] Both parallel processes are completely dead.\n")

    # ---- SERIAL: These run normally after ----
    step_5()
    step_6()
    step_7()

import cv2
import threading
import time


def open_camera(max_index=5):
    """Try common Windows/OpenCV backends and indexes; return (cap, index, backend)."""
    backends = [
        ("CAP_DSHOW", cv2.CAP_DSHOW),
        ("CAP_MSMF", cv2.CAP_MSMF),
        ("CAP_ANY", cv2.CAP_ANY),
    ]

    for index in range(max_index + 1):
        for backend_name, backend in backends:
            cap = cv2.VideoCapture(index, backend)
            if not cap.isOpened():
                cap.release()
                continue

            # Warm up a few frames; some cameras need this before reads succeed.
            for _ in range(8):
                ret, frame = cap.read()
                if ret and frame is not None:
                    print(f"[+] Camera opened using {backend_name} at index {index}.")
                    return cap, index, backend_name
                time.sleep(0.05)

            cap.release()

    return None, None, None

# 1. Simulate High Thread Count
def worker_task():
    while True:
        # Just a dummy task to keep a thread "alive"
        time.sleep(1)

def spawn_threads(count=30):
    for i in range(count):
        t = threading.Thread(target=worker_task, daemon=True)
        t.start()
    print(f"[*] Spawned {count} background threads.")

if __name__ == "__main__":
    print("--- [Mock-Threat] Starting Simulation ---")
    
    # Start background thread activity only.
    spawn_threads(35)
    
    # 3. Access the Camera
    cap, cam_index, backend_name = open_camera(max_index=6)
    if cap is None:
        print("Error: Could not access camera on indexes 0-6 with available backends.")
        print("Hint 1: Run recovery.py as Administrator to re-enable camera hardware.")
        print("Hint 2: Close apps like Teams/Zoom/OBS/Camera and retry.")
        print("Hint 3: If this is a USB camera, unplug/replug it and run the test again.")
    else:
        print(
            f"[!] Camera is now ACTIVE in headless mode using {backend_name} "
            f"(index {cam_index}). Press Ctrl+C to stop."
        )
        try:
            while True:
                ret, frame = cap.read()
                if not ret or frame is None:
                    print("[!] Camera stream read failed. Stopping test.")
                    break
                time.sleep(0.01)
        except KeyboardInterrupt:
            print("\n[*] Stopping simulation by user request.")
        finally:
            cap.release()

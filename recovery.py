from killswitch import HardwareKillSwitch


def force_enable_camera():
    """Recover camera access by re-enabling camera devices."""
    print("--- Huristi: Camera Recovery ---")
    return HardwareKillSwitch().enable_camera()


def force_enable_all_capture():
    """Recover camera and microphone access together."""
    print("--- Huristi: Full Capture Recovery ---")
    return HardwareKillSwitch().enable_all_capture()

if __name__ == "__main__":
    force_enable_camera()
    input("\nPress Enter to exit...")
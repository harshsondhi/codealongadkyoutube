from datetime import datetime


def get_current_time() -> dict:
    """Get the current date and time."""
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"--- Tool: get_current_time returning current time: {current_time} ---")
    return {
        "status": "success",
        "current_time": current_time
    }
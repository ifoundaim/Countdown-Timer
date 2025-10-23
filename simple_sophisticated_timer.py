#!/usr/bin/env python3
"""
Simple Sophisticated Countdown Timer
A cleaner implementation of the sophisticated countdown timer.
"""

import time

def sophisticated_countdown_simple(seconds):
    """
    Simple sophisticated countdown timer.
    
    Args:
        seconds (int): Number of seconds to countdown from
    """
    remaining = seconds
    last_display_time = time.time()
    
    print(f"Starting countdown from {seconds}")
    
    while remaining > 0:
        current_time = time.time()
        
        # Display current value every 0.5 seconds
        if current_time - last_display_time >= 0.5:
            print(f"Remaining: {remaining}")
            last_display_time = current_time
        
        # Check if we need to tick (every 1 second)
        # This is a simplified approach - in practice you'd use threading
        # for true 1000ms precision, but this demonstrates the concept
        time.sleep(0.1)  # Small delay to prevent busy waiting
        
        # Simulate the tick happening every second
        # In a real implementation, this would be handled by a separate thread
        if int(current_time) != int(last_display_time):
            remaining -= 1
    
    print("liftoff!")
    return

def precise_sophisticated_countdown(seconds):
    """
    More precise version using threading for true 1000ms tick intervals.
    """
    import threading
    
    remaining = seconds
    running = True
    last_display_time = time.time()
    
    def tick_worker():
        nonlocal remaining, running
        while running and remaining > 0:
            time.sleep(1.0)  # Exactly 1000ms
            if running:
                remaining -= 1
                if remaining <= 0:
                    print("liftoff!")
                    running = False
    
    def display_worker():
        nonlocal last_display_time
        while running:
            current_time = time.time()
            if current_time - last_display_time >= 0.5:
                print(f"Remaining: {remaining}")
                last_display_time = current_time
            time.sleep(0.1)
    
    print(f"Starting precise countdown from {seconds}")
    
    # Start tick thread
    tick_thread = threading.Thread(target=tick_worker)
    tick_thread.daemon = True
    tick_thread.start()
    
    # Start display thread
    display_thread = threading.Thread(target=display_worker)
    display_thread.daemon = True
    display_thread.start()
    
    # Wait for completion
    tick_thread.join()
    display_thread.join()

if __name__ == "__main__":
    print("=== SIMPLE SOPHISTICATED TIMER ===")
    sophisticated_countdown_simple(5)
    
    print("\n" + "="*40 + "\n")
    
    print("=== PRECISE SOPHISTICATED TIMER ===")
    precise_sophisticated_countdown(5)

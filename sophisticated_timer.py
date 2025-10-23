#!/usr/bin/env python3
"""
Sophisticated Countdown Timer
A precise countdown timer with 1000ms tick intervals and 0.5s display updates.
"""

import time
import threading
from datetime import datetime

class SophisticatedTimer:
    def __init__(self, initial_count):
        """
        Initialize the countdown timer.
        
        Args:
            initial_count (int): Starting countdown number
        """
        self.remaining = initial_count
        self.running = False
        self.tick_thread = None
        self.display_thread = None
        self.last_display_time = 0
        
    def tick(self):
        """
        Tick function: reduces remaining number by 1.
        Returns True if timer should continue, False if liftoff.
        """
        if self.remaining <= 0:
            print("liftoff!")
            self.running = False
            return False
            
        # Reduce remaining number by one
        self.remaining -= 1
        return True
    
    def display_current_value(self):
        """
        Print the current remaining value if enough time has passed.
        """
        current_time = time.time()
        # Only print every 0.5 seconds (500ms)
        if current_time - self.last_display_time >= 0.5:
            print(f"Remaining: {self.remaining}")
            self.last_display_time = current_time
    
    def start_timer(self):
        """
        Start the countdown timer with precise timing.
        """
        print(f"Starting countdown from {self.remaining}")
        self.running = True
        self.last_display_time = time.time()
        
        # Start the tick thread (1000ms intervals)
        self.tick_thread = threading.Thread(target=self._tick_loop)
        self.tick_thread.daemon = True
        self.tick_thread.start()
        
        # Start the display thread (500ms intervals)
        self.display_thread = threading.Thread(target=self._display_loop)
        self.display_thread.daemon = True
        self.display_thread.start()
        
        # Wait for timer to complete
        while self.running:
            time.sleep(0.1)  # Small delay to prevent busy waiting
            
        print("Timer completed!")
    
    def _tick_loop(self):
        """
        Internal tick loop that runs every 1000ms.
        """
        while self.running:
            if not self.tick():
                break
            time.sleep(1.0)  # 1000ms = 1 second
    
    def _display_loop(self):
        """
        Internal display loop that updates every 500ms.
        """
        while self.running:
            self.display_current_value()
            time.sleep(0.5)  # 500ms = 0.5 seconds

def sophisticated_countdown(seconds):
    """
    Create and run a sophisticated countdown timer.
    
    Args:
        seconds (int): Number of seconds to countdown from
    """
    timer = SophisticatedTimer(seconds)
    timer.start_timer()

def test_sophisticated_timer():
    """
    Test the sophisticated timer with different values.
    """
    print("=== SOPHISTICATED COUNTDOWN TIMER TESTS ===\n")
    
    # Test with 5 seconds
    print("Test 1: 5-second countdown")
    sophisticated_countdown(5)
    
    print("\n" + "="*50 + "\n")
    
    # Test with 3 seconds
    print("Test 2: 3-second countdown")
    sophisticated_countdown(3)
    
    print("\n" + "="*50 + "\n")
    
    # Test with 10 seconds
    print("Test 3: 10-second countdown")
    sophisticated_countdown(10)

if __name__ == "__main__":
    # Run a quick test
    print("Running sophisticated countdown timer...")
    sophisticated_countdown(10)
    
    # Uncomment to run full test suite
    # test_sophisticated_timer()

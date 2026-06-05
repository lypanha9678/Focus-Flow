#!/usr/bin/env python3
import time
import sys
import csv
import os
from datetime import datetime

# ANSI Colors
RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
MAGENTA = "\033[35m"

CSV_PATH = 'focus_sessions.csv'

def log_session(task_name, duration_mins):
    file_exists = os.path.exists(CSV_PATH)
    try:
        with open(CSV_PATH, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(['Timestamp', 'Task Name', 'Duration (Mins)'])
            writer.writerow([datetime.now().strftime('%Y-%m-%d %H:%M:%S'), task_name, duration_mins])
        print(f"\n{GREEN}✔ Session successfully logged to {CSV_PATH}!{RESET}")
    except Exception as e:
        print(f"\n{RED}Error writing log to CSV: {e}{RESET}")

def run_countdown(seconds, task_name):
    total = seconds
    print(f"\n{BOLD}{MAGENTA}Focusing on: {task_name}{RESET}")
    print("Press Ctrl+C to abort and discard session.\n")
    
    try:
        while seconds > 0:
            mins, secs = divmod(seconds, 60)
            time_str = f"{mins:02d}:{secs:02d}"
            
            # Draw ASCII Progress Bar (20 steps total)
            progress = (total - seconds) / total
            bar_len = int(progress * 20)
            progress_bar = f"[{'=' * bar_len}{' ' * (20 - bar_len)}]"
            
            # Print inline countdown
            sys.stdout.write(f"\r{CYAN}{progress_bar} {time_str}{RESET} remaining...")
            sys.stdout.flush()
            
            time.sleep(1)
            seconds -= 1
            
        sys.stdout.write(f"\r{GREEN}[====================] 00:00 - Session Complete!{RESET}\n")
        log_session(task_name, round(total / 60, 1))
    except KeyboardInterrupt:
        print(f"\n\n{RED}⚠ Session aborted. Progress was not logged.{RESET}\n")

def display_stats():
    if not os.path.exists(CSV_PATH):
        print(f"{YELLOW}No focus sessions found in database.{RESET}")
        return
        
    try:
        total_mins = 0
        session_count = 0
        print(f"\n{BOLD}{CYAN}--- FOCUS HISTORY LOG ---{RESET}")
        with open(CSV_PATH, mode='r', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader, None)  # Skip header
            for row in reader:
                if row:
                    print(f"[{row[0]}] {row[1]:<25} | {row[2]} mins")
                    total_mins += float(row[2])
                    session_count += 1
        print(f"{BOLD}{CYAN}-------------------------{RESET}")
        print(f"Total focus runs: {GREEN}{session_count}{RESET}")
        print(f"Cumulative time:  {GREEN}{total_mins:.1f} minutes{RESET}\n")
    except Exception as e:
        print(f"{RED}Error reading CSV statistics: {e}{RESET}")

def main():
    while True:
        print(f"\n{BOLD}{CYAN}==================================================")
        print(f"            FOCUS-FLOW: PRODUCTIVITY HUB          ")
        print(f"=================================================={RESET}")
        print("Select session type:")
        print("1) Focus Session (25 mins)")
        print("2) Short Break (5 mins)")
        print("3) Long Break (15 mins)")
        print("4) View Analytics Ledger")
        print("Q) Exit System")
        
        choice = input("\nChoice: ").strip()
        
        if choice.upper() == 'Q':
            print("\nStay focused! Goodbye.\n")
            sys.exit(0)
            
        if choice == '1':
            task = input("What are you working on? ").strip()
            if not task:
                task = "General Focus Run"
            run_countdown(1500, task)  # 25 mins
        elif choice == '2':
            run_countdown(300, "Short Break Rest")  # 5 mins
        elif choice == '3':
            run_countdown(900, "Long Break Rest")  # 15 mins
        elif choice == '4':
            display_stats()
        else:
            print(f"{RED}Invalid choice! Select options 1-4 or Q.{RESET}")

if __name__ == "__main__":
    main()

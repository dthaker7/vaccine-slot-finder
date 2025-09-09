#This was one of my undergrad projects which I completed in my second year.

import requests
from datetime import datetime, timedelta
import time

def fetch_slots_by_pincode(pincode, date):
    url = f"https://cdn-api.co-vin.in/api/v2/appointment/sessions/public/calendarByPin?pincode={pincode}&date={date}"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        return data.get("centers", [])
    else:
        print(f"Error: {response.status_code}")
        return []

def display_slots(centers):
    for center in centers:
        sessions_with_slots = [s for s in center['sessions'] if s['available_capacity'] > 0]
        if not sessions_with_slots:
            continue
        print(f"\nCenter: {center['name']}")
        print(f"Address: {center['address']}")
        print(f"Fee Type: {center['fee_type']}")
        for s in sessions_with_slots:
            print(f"  Date: {s['date']}")
            print(f"  Vaccine: {s['vaccine']}")
            print(f"  Available Capacity: {s['available_capacity']}")
            print(f"  Minimum Age Limit: {s['min_age_limit']}")
            print("-"*40)

def main():
    print("=== CoWIN Vaccine Slot Finder by PIN Code ===")
    pincode = input("Enter your PIN code: ").strip()
    days_to_check = 7  # check for next 7 days

    while True:
        slots_found = False
        for i in range(days_to_check):
            date = (datetime.today() + timedelta(days=i)).strftime("%d-%m-%Y")
            centers = fetch_slots_by_pincode(pincode, date)
            centers_with_slots = [c for c in centers if any(s['available_capacity'] > 0 for s in c['sessions'])]
            
            if centers_with_slots:
                print(f"\n=== Available Slots for {date} ===")
                display_slots(centers_with_slots)
                slots_found = True

        if not slots_found:
            print("\nNo available slots in the next 7 days. Retrying in 5 minutes...")
        
        # Wait 5 minutes before checking again
        time.sleep(300)

if __name__ == "__main__":
    main()

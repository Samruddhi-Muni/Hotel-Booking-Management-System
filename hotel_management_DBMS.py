#Dbms
import mysql.connector

# Connect to MySQL
try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',             # replace with your MySQL username
        password='user',         # replace with your password
        database='hotel_booking' # your database name
    )
    cursor = conn.cursor(dictionary=True)
except mysql.connector.Error as err:
    print(f"Connection error: {err}")
    exit()

def login_user():
    username = input("Enter your username: ")
    cursor.execute("INSERT IGNORE INTO users (username) VALUES (%s)", (username,))
    conn.commit()
    cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
    user = cursor.fetchone()
    return user['id'], username

def list_hotels():
    cursor.execute("""
        SELECT h.id AS hotel_id, h.name AS hotel_name, r.room_type
        FROM hotels h JOIN rooms r ON h.id = r.hotel_id
    """)
    rows = cursor.fetchall()

    hotel_map = {}
    for row in rows:
        if row['hotel_id'] not in hotel_map:
            hotel_map[row['hotel_id']] = {'name': row['hotel_name'], 'rooms': []}
        hotel_map[row['hotel_id']]['rooms'].append(row['room_type'])

    print("\nAvailable Hotels & Rooms:")
    for hid, h in hotel_map.items():
        print(f"{hid}: {h['name']} -> {', '.join(h['rooms'])}")
    return hotel_map

def book_room(user_id):
    hotel_map = list_hotels()
    try:
        hotel_id = int(input("Enter Hotel ID to book: "))
    except ValueError:
        print("Invalid input. Please enter a valid Hotel ID.")
        return

    room_type = input("Enter Room Type to book: ")

    if hotel_id not in hotel_map or room_type not in hotel_map[hotel_id]['rooms']:
        print("Invalid hotel or room type.")
        return

    cursor.execute("""
        INSERT INTO bookings (user_id, hotel_id, room_type, status, date)
        VALUES (%s, %s, %s, 'Confirmed', NOW())
    """, (user_id, hotel_id, room_type))
    conn.commit()
    print("✅ Room booked successfully.")

def show_booking_history(user_id):
    cursor.execute("""
        SELECT b.id, h.name AS hotel_name, b.room_type, b.date, b.status
        FROM bookings b JOIN hotels h ON b.hotel_id = h.id
        WHERE b.user_id = %s
        ORDER BY b.date DESC
    """, (user_id,))
    bookings = cursor.fetchall()

    if not bookings:
        print("No bookings yet.")
    else:
        for b in bookings:
            print(f"[{b['id']}] {b['hotel_name']} - {b['room_type']} - {b['date']} - {b['status']}")

def cancel_booking(user_id):
    show_booking_history(user_id)
    try:
        booking_id = int(input("Enter booking ID to cancel: "))
    except ValueError:
        print("Invalid input. Please enter a valid Booking ID.")
        return

    cursor.execute("UPDATE bookings SET status='Cancelled' WHERE id=%s AND user_id=%s", (booking_id, user_id))
    if cursor.rowcount == 0:
        print("⚠️ Invalid booking ID or not your booking.")
    else:
        conn.commit()
        print("❌ Booking cancelled.")

def main():
    user_id, username = login_user()
    print(f"Welcome, {username}!")

    while True:
        print("\nWhat would you like to do?")
        print("1. View Available Hotels")
        print("2. Book a Room")
        print("3. View Booking History")
        print("4. Cancel a Booking")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            list_hotels()
        elif choice == '2':
            book_room(user_id)
        elif choice == '3':
            show_booking_history(user_id)
        elif choice == '4':
            cancel_booking(user_id)
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

    cursor.close()
    conn.close()

if __name__ == "__main__":
    main()

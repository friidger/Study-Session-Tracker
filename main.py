import json
import time
from datetime import date

def measure_timer():
    input("Press Enter to start")
    start = time.monotonic()
    input("Press Enter to stop")
    elapsed_seconds = round(time.monotonic() - start)
    whole_hours = elapsed_seconds // 3600
    remaining_minutes = (elapsed_seconds // 60) % 60
    remaining_seconds = elapsed_seconds % 60
    return whole_hours, remaining_minutes, remaining_seconds

def load_sessions():
    try:
        with open("sessions.json", "r") as file:
            loaded = json.load(file)
        return loaded
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_sessions(sessions):
    with open("sessions.json", "w") as file:
        json.dump(sessions, file)

def add_session(sessions, input_subject, input_date, input_minutes):
    new_session = {"subject": input_subject, "date": input_date, "duration_minutes": input_minutes}
    sessions.append(new_session)
    save_sessions(sessions)

def view_sessions(sessions):
    if len(sessions) == 0:
        print("No Sessions Recorded")
    else:
        for index in range(len(sessions)):
            session = sessions[index]
            display_number = index + 1
            total_seconds = session["duration_minutes"] * 60
            total_seconds = round(total_seconds)
            easy_hours = total_seconds // 3600
            easy_minutes = (total_seconds % 3600) // 60
            easy_seconds = total_seconds % 60
            easy_duration = ""
            if easy_hours != 0:
                if easy_hours == 1:
                    easy_duration += f"{easy_hours} hour "
                else:
                    easy_duration += f"{easy_hours} hours "
            if easy_minutes != 0:
                if easy_minutes == 1:
                    easy_duration += f"{easy_minutes} minute "
                else:
                    easy_duration += f"{easy_minutes} minutes "
            if easy_seconds != 0:
                if easy_seconds == 1:
                    easy_duration += f"{easy_seconds} second"
                else:
                    easy_duration += f"{easy_seconds} seconds"
            print(f"{display_number}: {session['subject']} - {session['date']} - {easy_duration}")

sessions_original = load_sessions()

running = True
while running:
    choice = input("What do you want to do? (Add / View / Quit) ")
    if choice.lower() == "add":
        session_subject = str(input("Enter the session's Subject: "))

        session_date = None

        while True:
            date_category = input("Custom date or today's date? (Custom / Today) ")

            if date_category.lower() == "custom":
                while True:
                    while True:
                        try:
                            session_date_year = int(input("Enter the session's year: "))
                            if session_date_year < 1:
                                print("Error, try inputting a number bigger then 0 for a year")
                            elif session_date_year > 9999:
                                print("Error, try inputting a number below 10000 for a year")
                            else:
                                break
                        except ValueError:
                            print("Invalid year input, try inputting a number for a year")

                    while True:
                        try:
                            session_date_month = int(input("Enter the session's month: "))
                            if session_date_month > 12 or session_date_month < 1:
                                print("Error, try inputting a month from 1 - 12")
                            else:
                                break
                        except ValueError:
                            print("Invalid month input, try inputting a number for a month")

                    while True:
                        try:
                            session_date_day = int(input("Enter the session's day: "))
                            try:
                                session_date = date(session_date_year, session_date_month, session_date_day).isoformat()
                                break
                            except ValueError:
                                print("Invalid day input, try inputting a valid day for the month you have chosen")
                        except ValueError:
                            print("Invalid day input, try inputting a number for a day")

                    break
                break

            elif date_category.lower() == "today":
                session_date = date.today().isoformat()
                break
            else:
                print("Invalid input, try again")

        session_duration = None

        while True:
            choice_time = input("Enter a time choice (Manual / Timer): ")
            if choice_time.lower() == "manual":
                while True:
                    while True:
                        try:
                            session_hours = int(input("Enter the session's hours: "))
                            if session_hours < 0:
                                print("Invalid number, try inputting a zero or positive number")
                            else:
                                break
                        except ValueError:
                            print("Invalid input, try inputting a number")
                    while True:
                        try:
                            session_minutes = int(input("Enter the session's minutes: "))
                            if session_minutes < 0 or session_minutes > 59:
                                print("Invalid number, try inputting a number between 0 - 59")
                            else:
                                break
                        except ValueError:
                            print("Invalid input, try inputting a number")
                    while True:
                        try:
                            session_seconds = int(input("Enter the session's seconds: "))
                            if session_seconds < 0 or session_seconds > 59:
                                print("Invalid number, try inputting a number between 0 - 59")
                            else:
                                break
                        except ValueError:
                            print("Invalid input, try inputting a number")

                    if session_seconds == 0 and session_minutes == 0 and session_hours == 0:
                        print("Duration must be more then 0")
                        continue
                    else:
                        session_duration = session_hours * 60 + session_minutes + session_seconds / 60
                        break

                break

            elif choice_time.lower() == "timer":
                while True:
                    hours, minutes, seconds = measure_timer()

                    session_duration = hours * 60 + minutes + seconds / 60
                    if session_duration == 0:
                        print("Duration must be more then 0 seconds, Start again")
                        continue
                    else:
                        break
                break

            else:
                print("Invalid input, try inputting again")

        add_session(sessions_original, session_subject, session_date, session_duration)

    elif choice.lower() == "view":
        view_sessions(sessions_original)

    elif choice.lower() == "quit":
        save_sessions(sessions_original)
        running = False

    else:
        print("Invalid choice, try again")
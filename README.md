# Study Session Tracker

The Study Session Tracker is a program that lets you record and organize your study sessions. Each session has a subject, date, and duration.

You can enter your study time manually or use a timer to measure how long you study. Every time you add a session, the program automatically saves it using JSON. When you run the program again, your saved sessions are loaded.

To use the Study Session Tracker, open your terminal in the project folder and run

```bash
python main.py
```

You have 3 options.

1. Add - Add a new study session to the tracker.

   First, enter the subject you studied. Then choose between today's date and a custom date. If you choose a custom date, enter the year, month, and day. If the date is invalid, the program will ask you to enter it again.

   Next, choose between Manual and Timer.

   - Manual - Enter the hours, minutes, and seconds yourself. If the total duration is zero or the input is invalid, the program will ask you to try again.
   - Timer - Press Enter to start the timer and press Enter again to stop it. The program calculates the duration automatically. If the timer records zero seconds, it will ask you to start again.

2. View - View your recorded study sessions in the order you added them. Each session displays its subject, date, and duration.

3. Quit - Save the current sessions and close the program. When you run the program again, your saved sessions will be loaded automatically.
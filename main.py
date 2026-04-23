from fastapi import FastAPI
import Reminder_system

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API working"}

@app.get("/reminders")
def get_reminders():
    data = Reminder_system.load_reminders("reminders.txt")
    return {"reminders": data}
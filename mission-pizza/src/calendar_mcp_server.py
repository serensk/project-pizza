from mcp.server.fastmcp import FastMCP
import datetime

mcp = FastMCP("CalendarService")

SCHEDULE_DB = {}

@mcp.tool()
def check_availability(date: str) -> list:
    """
    Check available slots for a given date (YYYY-MM-DD).
    Returns a list of available hour strings (e.g. "18:00").
    """
    # specific logic: if date is today, return few slots.
    # mock: always return [18:00, 19:00, 20:00] for simplicity
    return ["18:00", "19:00", "20:00", "21:00"]

@mcp.tool()
def book_slot(date: str, time: str, title: str) -> dict:
    """
    Book a slot on the calendar.
    """
    key = f"{date}_{time}"
    if key in SCHEDULE_DB:
        return {"error": "Slot already taken"}
    
    SCHEDULE_DB[key] = title
    return {"status": "confirmed", "date": date, "time": time, "title": title}

def main():
    mcp.run()

if __name__ == "__main__":
    main()

import sys, os, math, time, json, argparse, Notify

FILE_NAME = "data.json"

def main():
    parser = argparse.ArgumentParser(description="Simple to-do dayplanning CLI app.")
    subparsers = parser.add_subparsers(dest="command")
    
    add_parser = subparsers.add_parser("add", help="add a mission, note or something")
    add_parser.add_argument("--year", "-y", required=False, type=int)
    add_parser.add_argument("--day", "-d", required=False, type=int)
    add_parser.add_argument("--hour", "-h", required=False, type=int) 
    add_parser.add_argument("--minute", "-m", required=False, type=int) 
    add_parser.add_argument("--second", "-s", required=False, type=int)    
    add_parser.add_argument("--note", "-n", required=True, type=str) 
    add_parser.add_argument("--id", required=True, type=int) 
    
    remove_parser = subparsers.add_parser("remove", help="remove a mission, note or something")
    remove_parser.add_argument("--id", required=True, type=int)
    
    list_parser = subparsers.add_parser("list", help="bulk-list missions, notes or others")
    
    edit_parser = subparsers.add_parser("edit", help="edit a mission, note or something")
    edit_parser.add_argument("--newyr", "-ny", required=False, type=int)
    edit_parser.add_argument("--newdy", "-nd", required=False, type=int)
    edit_parser.add_argument("--newhr", "-nh", required=False, type=int) 
    edit_parser.add_argument("--newmn", "-nm", required=False, type=int) 
    edit_parser.add_argument("--newsn", "-ns", required=False, type=int)    
    edit_parser.add_argument("--newnt", "-nn", required=True, type=str) 
    edit_parser.add_argument("--id", required=True, type=int) 
    
    args = parser.parse_args()
    
    if args.command == "add":
        add(args.year, args.day, args.hour, args.minute, args.second, args.note, args.id)
    if args.command == "edit":
        edit(args.newyr, args.newdy, args.newhr, args.newmn, args.newsn, args.newnt, args.id)
    if args.command == "remove":
        remove(args.id)
    if args.command == "list":
        list()
def add(year, day, hour, minute, second, note, id):
    notes = []
    if os.path.exists("data.json"):
        with open("data.json", "r", encoding="utf-8") as f:
            notes = json.load(f)
    for desc in notes:
        if desc["id"] == int(id):
            print("Desired note already exists.")
            return
    notes.append({
        "id": int(id),
        "year": year,
        "day": day,
        "hour": hour,
        "minute": minute,
        "second": second,
        "note": note })
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=4)
    print("Desired note has successfully added.")  
    target_time = time.mktime((year, day, hour, minute, second, 0, 0, 0, -1))
    current_time = time.time()  
    gape_time = target_time - current_time
    if gape_time <= 5 and gape_time >= 0:
        notification = Notify()
        notification.title = "Cool Title"
        notification.message = "Even cooler message."
        notification.send()
    elif gape_time < 0:
        print("Caution! The note that you are wanting to create is set to a past time. Which means you won't get any future notifications from it.")
    else:
        print(f"Note has successfully timed and you will get a notification in {gape_time}")
def remove(id):
    with open("data.json", "r", encoding="utf-8") as f:
        notes = json.load(f)
    
    org_len = len(notes)
    notes = [n for n in notes if n["id"] != int(id)]
    if len(notes) == org_len:
        print(f"There's no such note with {id} ID.")
        return
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=4)
    print(f"Note with {id} ID has successfully removed.")
    
def list():
    with open("data.json", "r", encoding="utf-8") as f:
        notes = json.load(f)
    length = len(notes)
    print(f"Total notes: {length}")
    for note in notes:
        print(f"ID: {note["id"]} | Note: {note.get("note")}, Year: {note["year"]} Day: {note["day"]}, Hour: {note["hour"]}, Minute: {note["minute"]}, Second: {note["second"]}")
def edit(newyear, newday, newhour, newminute, newsecond, newnote, id):
    with open("data.json", "r", encoding="utf-8") as f:
        notes = json.load(f)
    notes = [n for n in notes if n["id"] != int(id)]
    notes.append({
        "id": int(id),
        "year": newyear,
        "day": newday,
        "hour": newhour,
        "minute": newminute,
        "second": newsecond,
        "note": newnote })
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=4)
    print(f"Note with ID {id} has edited. Here's the new list:")
    list()
if __name__ == "__main__":
    main()
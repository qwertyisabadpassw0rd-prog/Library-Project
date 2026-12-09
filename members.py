from books import next_id
import datetime

def add_member(members: dict, name: str, email: str) ->dict:

    if not name or not email:
        raise ValueError("Member's naam and pata = ????")

    member_id = next_id("M", members.keys())
    members[member_id] = {
        "id": member_id, 
        "name": name,
        "email": email,
        "joined": datetime.date.today()
    }
    print(type(datetime.date.today()))
    return members[member_id]
from db import personal_data_collection, notes_collection
from datetime import datetime, timezone


def update_goals(existing, goals):
    existing["goals"] = goals
    personal_data_collection.update_one(
        {"_id": existing["_id"]}, {"$set": {"goals": goals}}
    )
    return existing


def update_general_info(existing, **kwargs):
    existing["general"] = kwargs
    personal_data_collection.update_one(
        {"_id": existing["_id"]}, {"$set": {"general": kwargs}}
    )
    return existing


def update_nutrition(existing, **kwargs):
    existing["nutrition"] = kwargs
    personal_data_collection.update_one(
        {"_id": existing["_id"]}, {"$set": {"nutrition": kwargs}}
    )
    return existing


def add_note(note, profile_id):
    new_note = {
        "user_id": profile_id,
        "text": note,
        "metadata": {"ingested": datetime.now(timezone.utc)},
    }
    result = notes_collection.insert_one(new_note)
    new_note["_id"] = result.inserted_id
    return new_note

def delete_note(_id):
    return notes_collection.delete_one({"_id": _id})

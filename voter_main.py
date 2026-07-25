from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


# -------------------------
# Voter Model
# -------------------------

class Voter(BaseModel):
    voter_id: int = Field(..., gt=0)
    name: str = Field(..., min_length=2)
    age: int = Field(..., ge=18)
    gender: str
    constituency: str
    has_voted: bool


# -------------------------
# In-Memory Dataset
# -------------------------

voters = [
    {
        "voter_id": 1,
        "name": "Harish",
        "age": 24,
        "gender": "Male",
        "constituency": "Hyderabad",
        "has_voted": False
    },
    {
        "voter_id": 2,
        "name": "Priya",
        "age": 29,
        "gender": "Female",
        "constituency": "Vijayawada",
        "has_voted": True
    },
    {
        "voter_id": 3,
        "name": "Rahul",
        "age": 35,
        "gender": "Male",
        "constituency": "Visakhapatnam",
        "has_voted": False
    },
    {
        "voter_id": 4,
        "name": "Sneha",
        "age": 42,
        "gender": "Female",
        "constituency": "Guntur",
        "has_voted": True
    },
    {
        "voter_id": 5,
        "name": "Arjun",
        "age": 31,
        "gender": "Male",
        "constituency": "Tirupati",
        "has_voted": False
    },
    {
        "voter_id": 6,
        "name": "Ananya",
        "age": 26,
        "gender": "Female",
        "constituency": "Nellore",
        "has_voted": False
    },
    {
        "voter_id": 7,
        "name": "Kiran",
        "age": 38,
        "gender": "Male",
        "constituency": "Kurnool",
        "has_voted": True
    },
    {
        "voter_id": 8,
        "name": "Meena",
        "age": 45,
        "gender": "Female",
        "constituency": "Anantapur",
        "has_voted": True
    },
    {
        "voter_id": 9,
        "name": "Ravi",
        "age": 33,
        "gender": "Male",
        "constituency": "Kadapa",
        "has_voted": False
    },
    {
        "voter_id": 10,
        "name": "Divya",
        "age": 28,
        "gender": "Female",
        "constituency": "Rajahmundry",
        "has_voted": False
    },
    {
        "voter_id": 11,
        "name": "Suresh",
        "age": 50,
        "gender": "Male",
        "constituency": "Eluru",
        "has_voted": True
    },
    {
        "voter_id": 12,
        "name": "Lakshmi",
        "age": 36,
        "gender": "Female",
        "constituency": "Ongole",
        "has_voted": True
    },
    {
        "voter_id": 13,
        "name": "Vikram",
        "age": 40,
        "gender": "Male",
        "constituency": "Chittoor",
        "has_voted": False
    },
    {
        "voter_id": 14,
        "name": "Pooja",
        "age": 23,
        "gender": "Female",
        "constituency": "Srikakulam",
        "has_voted": False
    },
    {
        "voter_id": 15,
        "name": "Manoj",
        "age": 47,
        "gender": "Male",
        "constituency": "Vizianagaram",
        "has_voted": True
    },
    {
        "voter_id": 16,
        "name": "Keerthi",
        "age": 30,
        "gender": "Female",
        "constituency": "Kakinada",
        "has_voted": True
    },
    {
        "voter_id": 17,
        "name": "Ajay",
        "age": 27,
        "gender": "Male",
        "constituency": "Machilipatnam",
        "has_voted": False
    },
    {
        "voter_id": 18,
        "name": "Bhavani",
        "age": 39,
        "gender": "Female",
        "constituency": "Nandyal",
        "has_voted": True
    },
    {
        "voter_id": 19,
        "name": "Ramesh",
        "age": 52,
        "gender": "Male",
        "constituency": "Amalapuram",
        "has_voted": True
    },
    {
        "voter_id": 20,
        "name": "Nandini",
        "age": 25,
        "gender": "Female",
        "constituency": "Bhimavaram",
        "has_voted": False
    },
    {
        "voter_id": 21,
        "name": "Vamsi",
        "age": 34,
        "gender": "Male",
        "constituency": "Mangalagiri",
        "has_voted": True
    },
    {
        "voter_id": 22,
        "name": "Kavya",
        "age": 22,
        "gender": "Female",
        "constituency": "Tenali",
        "has_voted": False
    },
    {
        "voter_id": 23,
        "name": "Naveen",
        "age": 41,
        "gender": "Male",
        "constituency": "Proddatur",
        "has_voted": True
    },
    {
        "voter_id": 24,
        "name": "Swathi",
        "age": 32,
        "gender": "Female",
        "constituency": "Puttur",
        "has_voted": False
    },
    {
        "voter_id": 25,
        "name": "Mahesh",
        "age": 46,
        "gender": "Male",
        "constituency": "Adoni",
        "has_voted": True
    },
    {
        "voter_id": 26,
        "name": "Aishwarya",
        "age": 27,
        "gender": "Female",
        "constituency": "Markapuram",
        "has_voted": True
    },
    {
        "voter_id": 27,
        "name": "Prakash",
        "age": 55,
        "gender": "Male",
        "constituency": "Hindupur",
        "has_voted": False
    },
    {
        "voter_id": 28,
        "name": "Sravani",
        "age": 24,
        "gender": "Female",
        "constituency": "Palakollu",
        "has_voted": False
    },
    {
        "voter_id": 29,
        "name": "Tarun",
        "age": 30,
        "gender": "Male",
        "constituency": "Narasaraopet",
        "has_voted": True
    },
    {
        "voter_id": 30,
        "name": "Mounika",
        "age": 37,
        "gender": "Female",
        "constituency": "Tadepalligudem",
        "has_voted": True
    },
    {
        "voter_id": 31,
        "name": "Chaitanya",
        "age": 43,
        "gender": "Male",
        "constituency": "Sattenapalli",
        "has_voted": False
    },
    {
        "voter_id": 32,
        "name": "Harini",
        "age": 29,
        "gender": "Female",
        "constituency": "Amaravati",
        "has_voted": True
    },
    {
        "voter_id": 33,
        "name": "Rohit",
        "age": 36,
        "gender": "Male",
        "constituency": "Pithapuram",
        "has_voted": False
    },
    {
        "voter_id": 34,
        "name": "Deepika",
        "age": 44,
        "gender": "Female",
        "constituency": "Samalkota",
        "has_voted": True
    },
    {
        "voter_id": 35,
        "name": "Surya",
        "age": 26,
        "gender": "Male",
        "constituency": "Bapatla",
        "has_voted": False
    },
    {
        "voter_id": 36,
        "name": "Niharika",
        "age": 33,
        "gender": "Female",
        "constituency": "Repalle",
        "has_voted": True
    },
    {
        "voter_id": 37,
        "name": "Yashwanth",
        "age": 48,
        "gender": "Male",
        "constituency": "Parvathipuram",
        "has_voted": True
    },
    {
        "voter_id": 38,
        "name": "Sowmya",
        "age": 21,
        "gender": "Female",
        "constituency": "Tekkali",
        "has_voted": False
    },
    {
        "voter_id": 39,
        "name": "Abhishek",
        "age": 39,
        "gender": "Male",
        "constituency": "Rayachoti",
        "has_voted": False
    },
    {
        "voter_id": 40,
        "name": "Shalini",
        "age": 51,
        "gender": "Female",
        "constituency": "Kovvur",
        "has_voted": True
    }
]


# -------------------------
# Home
# -------------------------

@app.get("/")
def home():
    return {
        "message": "Voter Management System"
    }


# -------------------------
# GET - Retrieve All Voters
# -------------------------

@app.get("/voters")
def get_all_voters():
    return voters


# -------------------------
# GET - Retrieve Voter By ID
# -------------------------

@app.get("/voters/{voter_id}")
def get_voter_by_id(voter_id: int):

    for voter in voters:
        if voter["voter_id"] == voter_id:
            return voter

    raise HTTPException(
        status_code=404,
        detail="Voter not found"
    )


# -------------------------
# POST - Add New Voter
# -------------------------

@app.post("/voters")
def add_new_voter(voter: Voter):

    # Check duplicate voter ID
    for v in voters:
        if v["voter_id"] == voter.voter_id:
            raise HTTPException(
                status_code=400,
                detail="Voter ID already exists"
            )

    # Add voter to in-memory list
    voters.append(voter.model_dump())

    return {
        "message": "Voter added successfully",
        "voter": voter
    }


# -------------------------
# PUT - Update Voter Details
# -------------------------

@app.put("/voters/{voter_id}")
def update_voter(voter_id: int, updated_voter: Voter):

    # Ensure voter ID in URL and body are same
    if voter_id != updated_voter.voter_id:
        raise HTTPException(
            status_code=400,
            detail="Voter ID in URL and body must be the same"
        )

    for index, voter in enumerate(voters):

        if voter["voter_id"] == voter_id:

            voters[index] = updated_voter.model_dump()

            return {
                "message": "Voter updated successfully",
                "voter": updated_voter
            }

    raise HTTPException(
        status_code=404,
        detail="Voter not found"
    )


# -------------------------
# DELETE - Remove Voter
# -------------------------

@app.delete("/voters/{voter_id}")
def delete_voter(voter_id: int):

    for voter in voters:

        if voter["voter_id"] == voter_id:

            voters.remove(voter)

            return {
                "message": "Voter deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Voter not found"
    )
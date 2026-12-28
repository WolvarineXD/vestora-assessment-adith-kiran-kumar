from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

from logic import (
    read_enquiries,
    count_people,
    find_largest_group,
    find_multi_brand_people,
    find_person_matches
)



# 1. Total different people
@app.get("/enquiries/count")
def get_people_count():
    enquiries = read_enquiries()
    return {"total_people": count_people(enquiries)}


# 2. Largest duplicate group
@app.get("/enquiries/largest-group")
def get_largest_group():
    enquiries = read_enquiries()
    return find_largest_group(enquiries)


# 3. People interested in multiple brands
@app.get("/enquiries/multi-brand")
def get_multi_brand_people():
    enquiries = read_enquiries()
    return {
        "multi_brand_people": find_multi_brand_people(enquiries)
    }


# 4. Find all enquiries belonging to the same person
@app.get("/enquiries/{enquiry_id}/matches")
def get_person_matches(enquiry_id: str):
    enquiries = read_enquiries()

    result = find_person_matches(enquiries, enquiry_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Enquiry ID not found"
        )

    return result
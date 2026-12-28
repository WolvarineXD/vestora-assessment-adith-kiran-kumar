import csv
from pathlib import Path

def read_enquiries(filename="enquiries.csv"):
    enquiries = []

    file_path = Path(__file__).parent / filename

    with open(file_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for rows in reader:
            enquiry = {
                "enquiry_id": rows["enquiry_id"],
                "received_at": rows["received_at"],
                "name": rows["name"],
                "phone": rows["phone"],
                "email": rows["email"],
                "brand": rows["brand"]
            }

            enquiries.append(enquiry)

    return enquiries
def normalize_phone(phone):
    phone = phone.replace(" ", "")
    phone = phone.replace("-", "")

    if phone.startswith("+91"):
        phone = phone[3:]

    if phone.startswith("0"):
        phone = phone[1:]

    return phone[-10:]

def normalize_email(email):
    email = email.strip()
    email = email.lower()
    return email

def find_duplicate_groups(enquiries):
    parent = {}

    for enquiry in enquiries:
        parent[enquiry["enquiry_id"]] = enquiry["enquiry_id"]

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def union(a, b):
        root_a = find(a)
        root_b = find(b)

        if root_a != root_b:
            parent[root_b] = root_a

    for i in range(len(enquiries)):
        for j in range(i + 1, len(enquiries)):
            phone1 = normalize_phone(enquiries[i]["phone"])
            phone2 = normalize_phone(enquiries[j]["phone"])

            email1 = normalize_email(enquiries[i]["email"])
            email2 = normalize_email(enquiries[j]["email"])

            phone_match = phone1 and phone2 and phone1 == phone2
            email_match = email1 and email2 and email1 == email2

            if phone_match or email_match:
                union(
                    enquiries[i]["enquiry_id"],
                    enquiries[j]["enquiry_id"]
                )

    groups = {}

    for enquiry in enquiries:
        root = find(enquiry["enquiry_id"])

        if root not in groups:
            groups[root] = []

        groups[root].append(enquiry)

    return list(groups.values())

def count_people(enquiries):
    groups = find_duplicate_groups(enquiries)
    return len(groups)

def find_largest_group(enquiries):
    groups = find_duplicate_groups(enquiries)

    largest_group = max(groups, key=len)

    return {
        "total_enquiries": len(largest_group),
        "enquiries": largest_group
    }

def find_multi_brand_people(enquiries):
    groups = find_duplicate_groups(enquiries)

    count = 0

    for group in groups:
        brands = set()

        for enquiry in group:
            if enquiry["brand"].strip():
                brands.add(enquiry["brand"].strip().lower())

        if len(brands) >= 2:
            count += 1

    return count

def get_enquiry_report(enquiries):
    return {
        "total_people": count_people(enquiries),
        "largest_group": find_largest_group(enquiries),
        "multi_brand_people": find_multi_brand_people(enquiries)
    }
def find_person_matches(enquiries, enquiry_id):

    enquiry_map = {
        enquiry["enquiry_id"]: enquiry
        for enquiry in enquiries
    }

    if enquiry_id not in enquiry_map:
        return None

    visited = {enquiry_id}

    queue = [(enquiry_id, "Starting enquiry")]

    result = []

    while queue:
        current_id, matched_by = queue.pop(0)

        current = enquiry_map[current_id]

        result.append({
            "enquiry": current,
            "matched_by": matched_by
        })

        for enquiry in enquiries:

            other_id = enquiry["enquiry_id"]

            if other_id in visited:
                continue

            phone1 = normalize_phone(current["phone"])
            phone2 = normalize_phone(enquiry["phone"])

            email1 = normalize_email(current["email"])
            email2 = normalize_email(enquiry["email"])

            reasons = []

            if phone1 and phone2 and phone1 == phone2:
                reasons.append("Phone")

            if email1 and email2 and email1 == email2:
                reasons.append("Email")

            if reasons:
                visited.add(other_id)

                queue.append((
                    other_id,
                    reasons
                ))

    return result
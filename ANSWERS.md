# Assessment Answers

## 1. How many different people are there?

There are **55 different people** across all the enquiries.

I identified people by comparing normalized phone numbers and email addresses. If either the phone number or email address matches, the enquiries are considered to belong to the same person.

## 2. How many enquiries does the largest group have? Look at that group and say what you notice.

The largest group contains **46 enquiries**.

Observations:
- The enquiries contain different names, even though some belong to the same person.
- Phone numbers are provided in different formats, such as with `+91`, spaces, hyphens, and leading zeros.
- Some enquiries have missing phone numbers but can still be connected through matching email addresses.
- The same person has made enquiries about multiple brands, including Roll Hub, Juice Bay, Dosa Lab, and Chai Point.
- Matching only by name would not reliably identify duplicate enquiries.

This demonstrates the importance of normalizing phone numbers and email addresses before comparing them. It also shows why transitive matching is necessary to group all enquiries belonging to the same person.

## 3. How many people asked about two or more brands?

**35 people** asked about two or more different brands.

I grouped enquiries belonging to the same person and counted the distinct brands in each group. A person is included in this count if their enquiries contain at least two different brands.
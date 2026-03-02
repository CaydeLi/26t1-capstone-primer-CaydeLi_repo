# Document your edge case here
- To get marks for this section you will need to explain to your tutor:
1) The edge case you identified

My edge case is when the frontend creates a student POST /students but does not provide mark, it meaning mark is missing or None. The README doesn’t clearly say what to do in this situation, but it matters because the /stats endpoint needs to calculate average, min and max across all students, and missing marks could cause errors or inconsistent results.

2) How you have accounted for this in your implementation

To handle this, in create_student I treat a missing mark as 0 by default. If mark is provided, I convert it to an integer and check that it is in 0–100; otherwise I return an error response. This keeps the database data type consistent, to avoids backend crashes, and ensures the stats calculation remains stable.
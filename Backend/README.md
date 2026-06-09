# CampusMate Backend

This backend provides a simple API for the CampusMate AI student support agent.

## Main Endpoint

POST /ask

Input:

{
  "question": "What is the admission fee?"
}

Output:

{
  "question": "What is the admission fee?",
  "category": "Admission",
  "answer": "The Admission Fee is PKR 20,000..."
}
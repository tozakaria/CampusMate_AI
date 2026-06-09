import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

AGENT_FOLDER = os.path.join(
    BASE_DIR,
    "CampusMate_converted_json_csv",
    "CampusMate_converted_data",
    "agent_data"
)

KB_FILE = os.path.join(AGENT_FOLDER, "CampusMate_Knowledge_Base__Knowledge_Base.csv")

kb = pd.read_csv(KB_FILE)


def classify_query(query):
    q = query.lower()

    if any(word in q for word in ["admission", "eligibility", "apply", "program", "documents", "test", "bscs", "computer science"]):
        return "Admission"

    if any(word in q for word in ["fee", "voucher", "challan", "installment", "payment", "invoice"]):
        return "Fee"

    if any(word in q for word in ["registration", "course", "courses", "enroll", "advisor"]):
        return "Registration"

    if any(word in q for word in ["attendance", "absence", "absences", "short attendance"]):
        return "Attendance"

    if any(word in q for word in ["portal", "nexus", "login"]):
        return "Portal"

    if any(word in q for word in ["id card", "parking", "cleaning", "sfc", "complaint"]):
        return "SFC"

    return "Unknown"


def direct_answer(query):
    q = query.lower()

    if ("pre-medical" in q or "premedical" in q) and ("bscs" in q or "computer science" in q):
        return "Admission", "Yes, Pre-Medical students can apply for BS Computer Science if they meet the minimum 50% requirement. Mathematics background is required, so Pre-Medical students may need to complete Mathematics deficiency courses in the first two semesters."

    if "documents" in q and ("after selection" in q or "required" in q or "admission" in q or "applying" in q or "online" in q):
        return "Admission", "During online application, students should upload soft copies/PDFs of the required documents through the website. After selection, original hard copies are required at the time of test/interview for verification."
    if "supplementary" in q and "apply" in q:
        return "Admission", "Yes, candidates who appeared in supplementary examinations can apply by submitting a certificate showing that they have appeared in the exam and expect to meet the minimum percentage required for the program."

    if "eligibility" in q and ("bscs" in q or "computer science" in q):
        return "Admission", "BS Computer Science requires minimum 50% in Intermediate, DAE, or A-Levels with Mathematics. Pre-Medical students must pass Mathematics deficiency courses of 6 credit hours in the first two semesters."

    if "admission fee" in q:
        return "Admission", "The Admission Fee is PKR 20,000. It is non-refundable and non-transferable."

    if "application processing fee" in q or "apf" in q:
        return "Admission", "The Application Processing Fee is PKR 3,000. It is non-refundable and non-transferable."

    if "print" in q and ("voucher" in q or "invoice" in q or "challan" in q):
        return "Fee", "To print or save your fee voucher, log in to MAJU Nexus, open the Invoices section, and check the Print/Save option for the required challan or invoice."

    if "courses" in q and ("not showing" in q or "not visible" in q or "portal" in q):
        return "Registration", "If required or core courses are not visible in the available course list, contact SFC or the Registration Department and request manual enrollment or advisor support."

    if "forgot" in q and "id card" in q:
        return "SFC", "Students are expected to carry their university ID card. If you forgot it, explain your case to SFC/security and ask whether temporary verification or entry permission is possible."

    if "lost" in q and "id card" in q:
        return "SFC", "If your ID card is lost, contact SFC for ID card replacement. A new card may require payment of the prescribed card fee."

    if "absences" in q or "absence" in q:
        return "Attendance", "According to the attendance policy notice, the allowed number of absences in a course is six."

    return None, None


def search_knowledge_base(query, top_n=1):
    stop_words = {
        "what", "is", "the", "a", "an", "how", "can", "i", "my", "are",
        "in", "on", "of", "for", "to", "do", "does", "me", "you", "your",
        "please", "tell", "about", "and"
    }

    query_words = query.lower().replace("?", "").split()
    query_words = [word for word in query_words if word not in stop_words]

    results = []

    for _, row in kb.iterrows():
        row_text = " ".join([str(value) for value in row.values]).lower()
        score = 0

        for word in query_words:
            if word in row_text:
                score += 1

        if score > 0:
            results.append((score, row))

    results = sorted(results, key=lambda x: x[0], reverse=True)
    return results[:top_n]


def get_answer_from_row(row):
    if "Clean Chunk" in kb.columns:
        return row["Clean Chunk"]
    if "Clean Answer" in kb.columns:
        return row["Clean Answer"]
    return " ".join([str(value) for value in row.values])


def campusmate_pipeline(query):
    category, answer = direct_answer(query)

    if answer is not None:
        return {
            "question": query,
            "category": category,
            "answer": answer
        }

    category = classify_query(query)

    if category == "Unknown":
        return {
            "question": query,
            "category": "General Support",
            "answer": "This appears to be a general student support or campus facility query. CampusMate does not currently have verified information for this specific request, but you may check MAJU Nexus announcements, campus noticeboards, or contact SFC for the latest confirmed guidance."
        }
    
    results = search_knowledge_base(query)

    if not results:
        answer = "This appears to be a general student support query. CampusMate does not currently have verified information for this specific request, but you may check MAJU Nexus announcements, campus noticeboards, or contact SFC for the latest confirmed guidance."
    else:
        _, row = results[0]
        answer = get_answer_from_row(row)

    return {
        "question": query,
        "category": category,
        "answer": answer
    }
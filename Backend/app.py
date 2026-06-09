from flask import Flask, request, jsonify
from flask_cors import CORS
from campusmate_ai import campusmate_pipeline, classify_query, search_knowledge_base, get_answer_from_row

app = Flask(__name__)
CORS(app)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "CampusMate backend is running",
        "endpoint": "/ask"
    })


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()

    if not data or "question" not in data:
        return jsonify({
            "error": "Please provide a question field."
        }), 400

    question = data["question"]
    result = campusmate_pipeline(question)

    return jsonify(result)

@app.route("/classify", methods=["POST"])
def classify():
    data = request.get_json()

    if not data or "question" not in data:
        return jsonify({
            "error": "Please provide a question field."
        }), 400

    question = data["question"]
    category = classify_query(question)

    return jsonify({
        "question": question,
        "category": category
    })

@app.route("/retrieve", methods=["POST"])
def retrieve():
    data = request.get_json()

    if not data or "question" not in data:
        return jsonify({
            "error": "Please provide a question field."
        }), 400

    question = data["question"]
    results = search_knowledge_base(question, top_n=3)

    retrieved = []

    for score, row in results:
        retrieved.append({
            "score": int(score),
            "answer": get_answer_from_row(row)
        })

    return jsonify({
        "question": question,
        "retrieved_results": retrieved
    })

@app.route("/generate-answer", methods=["POST"])
def generate_answer():
    data = request.get_json()

    if not data or "question" not in data:
        return jsonify({
            "error": "Please provide a question field."
        }), 400

    question = data["question"]
    result = campusmate_pipeline(question)

    return jsonify({
        "question": result["question"],
        "category": result["category"],
        "generated_answer": result["answer"]
    })

@app.route("/application-help", methods=["POST"])
def application_help():
    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Please provide applicant data."
        }), 400

    required_fields = ["name", "program", "qualification", "percentage", "background", "result_status"]
    missing_fields = []

    for field in required_fields:
        if field not in data or data[field] in ["", None]:
            missing_fields.append(field)

    if missing_fields:
        return jsonify({
            "status": "Incomplete",
            "missing_fields": missing_fields,
            "message": "Please provide the missing applicant information so CampusMate can guide you properly."
        })

    name = data["name"]
    program = data["program"]
    qualification = data["qualification"]
    percentage = float(data["percentage"])
    background = data["background"]
    result_status = data["result_status"]

    required_documents = []

    if "awaiting" in result_status.lower():
        if "first_year_marksheet" not in data or data["first_year_marksheet"] in ["", None]:
            required_documents.append("first_year_marksheet")

        if "second_year_admit_card" not in data or data["second_year_admit_card"] in ["", None]:
            required_documents.append("second_year_admit_card")

        if required_documents:
            return jsonify({
                "status": "Incomplete",
                "missing_documents": required_documents,
                "message": "For Intermediate result-awaiting applicants, previous academic record is required. Please provide 1st year marksheet and 2nd year admit card."
            })

    guidance = "Applicant information received successfully."

    if "computer science" in program.lower() or "bscs" in program.lower():
        if percentage >= 50:
            if "pre-medical" in background.lower():
                guidance = "You meet the basic percentage requirement for BS Computer Science. Mathematics background is required. Pre-Medical students may need to complete deficiency courses."
            else:
                guidance = "You meet the basic percentage requirement for BS Computer Science."
        else:
            guidance = "For BS Computer Science, minimum 50% is required. Based on the provided percentage, you may not meet the basic eligibility criteria."

    elif "bba" in program.lower():
        if percentage >= 50:
            guidance = "You meet the basic percentage requirement for BBA."
        else:
            guidance = "For BBA, minimum 50% is required. Based on the provided percentage, you may not meet the basic eligibility criteria."

    else:
        guidance = "Your application details are recorded. Please verify exact eligibility from the admission office or official admission criteria."

    return jsonify({
        "status": "Complete",
        "name": name,
        "program": program,
        "qualification": qualification,
        "percentage": percentage,
        "background": background,
        "result_status": result_status,
        "guidance": guidance
    })

@app.route("/email-support", methods=["POST"])
def email_support():
    data = request.get_json()

    if not data or "email_text" not in data:
        return jsonify({
            "error": "Please provide an email_text field."
        }), 400

    email_text = data["email_text"]
    q = email_text.lower()

    category = classify_query(email_text)

    if "voucher" in q or "fee" in q or "challan" in q:
        reply = (
            "Dear Student, thank you for contacting us. "
            "For fee voucher or challan-related issues, please check the Invoices section in MAJU Nexus. "
            "If the voucher is not visible or there is an incorrect amount, please share your student ID, semester, and screenshot of the issue with SFC for verification."
        )

    elif "id card" in q:
        reply = (
            "Dear Student, thank you for contacting us. "
            "For ID card-related issues, please visit or contact SFC. "
            "If your ID card is lost or damaged, a replacement card may be issued after verification and applicable fee payment."
        )

    elif "attendance" in q or "absences" in q:
        reply = (
            "Dear Student, thank you for contacting us. "
            "For attendance-related concerns, please first contact the concerned course teacher or Head of Department. "
            "If the issue remains unresolved, you may share the course details with SFC for further guidance."
        )

    elif "registration" in q or "course" in q or "courses" in q:
        reply = (
            "Dear Student, thank you for contacting us. "
            "For course registration or course visibility issues, please contact SFC or the Registration Department. "
            "Please include your student ID, program, semester, and the course name/code so the issue can be checked properly."
        )

    elif "admission" in q or "apply" in q or "eligibility" in q:
        reply = (
            "Dear Applicant, thank you for contacting us. "
            "For admission-related guidance, please share your desired program, previous qualification, marks/percentage, and result status. "
            "The admission team can then guide you about eligibility and next steps."
        )

    else:
        reply = (
            "Dear Student, thank you for contacting us. "
            "Your query has been noted. Please share your student ID, program, semester, and relevant screenshot or details so the concerned department can guide you accurately."
        )

    return jsonify({
        "email_text": email_text,
        "detected_category": category,
        "suggested_reply": reply
    })    

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "shadow_cases_key"

# All five mystery cases are stored in this dictionary.
cases = {
    1: {
        "title": "The Missing Diamond",
        "difficulty": "Easy",
        "story": "A precious diamond disappeared from the Royal Museum at 9 PM. Three people were near the display that evening.",
        "clues": [
            "The museum camera stopped working at 9 PM.",
            "A muddy footprint was found near the display.",
            "The cleaner had access to the storage room."
        ],
        "suspects": ["John - Museum Guard", "Sarah - Museum Guide", "David - Cleaner"],
        "answer": "David - Cleaner",
        "explanation": "David had access to the storage room. The muddy footprint near the display connects him to the theft."
    },
    2: {
        "title": "The Midnight Murder",
        "difficulty": "Medium",
        "story": "Businessman Mr. Thomas was found dead in his office near midnight. Three people were in the building.",
        "clues": [
            "The office clock stopped at 11:45 PM.",
            "A broken glass was found near the desk.",
            "Robert had argued with Mr. Thomas about money."
        ],
        "suspects": ["Robert - Business Partner", "Emily - Secretary", "Michael - Security Guard"],
        "answer": "Robert - Business Partner",
        "explanation": "Robert had a serious financial disagreement with Mr. Thomas and was present in the building."
    },
    3: {
        "title": "The Museum Heist",
        "difficulty": "Hard",
        "story": "An ancient painting disappeared during an evening exhibition at the city museum.",
        "clues": [
            "The security alarm was switched off manually.",
            "A security access card was found near the exit.",
            "Daniel was responsible for museum security."
        ],
        "suspects": ["Alex - Artist", "Daniel - Security Officer", "Peter - Visitor"],
        "answer": "Daniel - Security Officer",
        "explanation": "Daniel was responsible for security and had access to the alarm system."
    },
    4: {
        "title": "The Locked Room Mystery",
        "difficulty": "Medium",
        "story": "Professor Henry was found unconscious inside his locked laboratory. A spare key was missing.",
        "clues": [
            "The laboratory door was locked.",
            "A spare laboratory key was missing.",
            "Mark had access to the spare keys."
        ],
        "suspects": ["Laura - Student", "Mark - Assistant", "James - Technician"],
        "answer": "Mark - Assistant",
        "explanation": "Mark had access to the spare keys and could enter the laboratory."
    },
    5: {
        "title": "The Billion Dollar Theft",
        "difficulty": "Hard",
        "story": "One billion dollars disappeared from a private bank. The security system showed no sign of a break-in.",
        "clues": [
            "The security system was accessed remotely.",
            "The transaction records were changed.",
            "Henry was responsible for the bank computer system."
        ],
        "suspects": ["William - Bank Manager", "Oliver - Cashier", "Henry - IT Officer"],
        "answer": "Henry - IT Officer",
        "explanation": "Henry maintained the bank computer system and had access needed to change the records."
    }
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/cases")
def show_cases():
    return render_template("cases.html", cases=cases)

@app.route("/case/<int:case_id>", methods=["GET", "POST"])
def investigation(case_id):
    case = cases.get(case_id)
    if case is None:
        return redirect(url_for("show_cases"))

    result = None
    explanation = None
    points = None

    # Keep a list of cases already solved during this browser session.
    solved = session.get("solved_cases", [])

    if request.method == "POST":
        selected = request.form.get("suspect")

        if selected == case["answer"]:
            result = "Correct! You solved the mystery."
            explanation = case["explanation"]

            if case_id not in solved:
                solved.append(case_id)
                session["solved_cases"] = solved
                points = 10
            else:
                points = 0
                result = "Correct! You have already earned points for this case."
        else:
            result = "Not quite. Review the clues and try again."
            points = 0

    total_score = len(solved) * 10

    return render_template(
        "investigation.html",
        case=case,
        case_id=case_id,
        result=result,
        explanation=explanation,
        points=points,
        total_score=total_score,
        solved=case_id in solved
    )

@app.route("/reset")
def reset_score():
    session.pop("solved_cases", None)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)

import random
from datetime import datetime

import streamlit as st
from supabase import create_client

st.set_page_config(page_title="Grade 10 Quiz", page_icon="📚")

questions = [
    {"id": "q01", "topic": "Mathematics", "question": "What is the value of 3² + 4²?", "options": ["25", "7", "12", "49"], "answer": "25", "explain": "3² = 9 and 4² = 16. The answer is 25."},
    {"id": "q02", "topic": "Mathematics", "question": "Solve for x: 2x + 6 = 16.", "options": ["5", "4", "6", "11"], "answer": "5", "explain": "Subtract 6, then divide by 2. x = 5."},
    {"id": "q03", "topic": "Mathematics", "question": "What is the slope of the line through (1, 2) and (3, 6)?", "options": ["2", "4", "1/2", "3"], "answer": "2", "explain": "Slope = (6 - 2) / (3 - 1) = 2."},
    {"id": "q04", "topic": "Mathematics", "question": "A triangle has a base of 10 cm and a height of 6 cm. What is its area?", "options": ["30 cm²", "60 cm²", "16 cm²", "26 cm²"], "answer": "30 cm²", "explain": "Area = 1/2 × base × height = 30 cm²."},
    {"id": "q05", "topic": "Science", "question": "Which part of the cell contains most of its genetic material?", "options": ["Nucleus", "Cell membrane", "Cytoplasm", "Ribosome"], "answer": "Nucleus", "explain": "The nucleus contains most of the cell's DNA."},
    {"id": "q06", "topic": "Science", "question": "What is the chemical symbol for sodium?", "options": ["Na", "S", "So", "N"], "answer": "Na", "explain": "Sodium's chemical symbol is Na."},
    {"id": "q07", "topic": "Science", "question": "Which process allows plants to make food using sunlight?", "options": ["Photosynthesis", "Respiration", "Digestion", "Fermentation"], "answer": "Photosynthesis", "explain": "Photosynthesis uses light energy to help plants make glucose."},
    {"id": "q08", "topic": "Science", "question": "What force keeps planets in orbit around the Sun?", "options": ["Gravity", "Friction", "Magnetism", "Air resistance"], "answer": "Gravity", "explain": "The Sun's gravity helps keep planets in orbit."},
    {"id": "q09", "topic": "English", "question": "Which sentence uses correct subject-verb agreement?", "options": ["The list of names is on the desk.", "The list of names are on the desk.", "The list of names were on the desk.", "The list of names be on the desk."], "answer": "The list of names is on the desk.", "explain": "The subject is the singular noun 'list,' so the verb is 'is.'"},
    {"id": "q10", "topic": "English", "question": "What is the main purpose of a thesis statement in an essay?", "options": ["To present the essay's central claim", "To list every source", "To end the essay", "To introduce a character"], "answer": "To present the essay's central claim", "explain": "A thesis statement presents the main point of an essay."},
    {"id": "q11", "topic": "English", "question": "Which word is closest in meaning to 'reluctant'?", "options": ["Unwilling", "Excited", "Certain", "Careless"], "answer": "Unwilling", "explain": "Reluctant means hesitant or unwilling."},
    {"id": "q12", "topic": "English", "question": "Which is an example of a metaphor?", "options": ["Time is a thief.", "She runs like the wind.", "The bell rang loudly.", "The room is very cold."], "answer": "Time is a thief.", "explain": "A metaphor directly compares two unlike things."},
    {"id": "q13", "topic": "Filipino", "question": "Ano ang tawag sa salitang naglalarawan sa pangngalan o panghalip?", "options": ["Pang-uri", "Pandiwa", "Pang-abay", "Pang-ukol"], "answer": "Pang-uri", "explain": "Ang pang-uri ay salitang naglalarawan sa pangngalan o panghalip."},
    {"id": "q14", "topic": "Filipino", "question": "Alin ang halimbawa ng tambalang salita?", "options": ["bahay-kubo", "maganda", "tumakbo", "masaya"], "answer": "bahay-kubo", "explain": "Ang bahay-kubo ay binubuo ng dalawang salitang pinagsama."},
    {"id": "q15", "topic": "Filipino", "question": "Ano ang pangunahing layunin ng tekstong argumentatibo?", "options": ["Manghikayat gamit ang mga dahilan at ebidensya", "Magbigay lamang ng panuto", "Magsalaysay ng kathang-isip", "Maglarawan ng isang lugar"], "answer": "Manghikayat gamit ang mga dahilan at ebidensya", "explain": "Sinusuportahan ng tekstong argumentatibo ang isang paninindigan."},
    {"id": "q16", "topic": "Filipino", "question": "Alin ang pangungusap na nasa aspektong naganap ng pandiwa?", "options": ["Nag-aral si Ana kagabi.", "Nag-aaral si Ana ngayon.", "Mag-aaral si Ana bukas.", "Nag-aaral na si Ana araw-araw."], "answer": "Nag-aral si Ana kagabi.", "explain": "Ang nag-aral ay nagpapakita ng kilos na natapos na."},
    {"id": "q17", "topic": "ICT", "question": "What does CPU stand for?", "options": ["Central Processing Unit", "Computer Power Utility", "Central Program User", "Control Processing Unit"], "answer": "Central Processing Unit", "explain": "CPU stands for Central Processing Unit."},
    {"id": "q18", "topic": "ICT", "question": "Which of these is an example of an operating system?", "options": ["Linux", "Google Chrome", "Microsoft Word", "Adobe Photoshop"], "answer": "Linux", "explain": "Linux is an operating system."},
    {"id": "q19", "topic": "ICT", "question": "What is the main purpose of a strong, unique password?", "options": ["To help protect an account from unauthorized access", "To make the screen brighter", "To increase internet speed", "To save battery power"], "answer": "To help protect an account from unauthorized access", "explain": "A strong, unique password helps protect an account."},
    {"id": "q20", "topic": "ICT", "question": "Which file extension is commonly used for a Python source file?", "options": [".py", ".html", ".jpg", ".mp3"], "answer": ".py", "explain": "Python source files commonly use the .py extension."}
]

def get_database():
    url = st.secrets.get("SUPABASE_URL", "")
    key = st.secrets.get("SUPABASE_SERVICE_ROLE_KEY", "")

    if url == "" or key == "":
        st.error("Please add your Supabase URL and secret key in Streamlit Secrets.")
        st.stop()

    return create_client(url, key)


def start_quiz():
    st.session_state.started = True
    st.session_state.finished = False
    st.session_state.quiz_questions = random.sample(questions, len(questions))
    st.session_state.option_orders = {}

    for question in questions:
        choices = question["options"].copy()
        random.shuffle(choices)
        st.session_state.option_orders[question["id"]] = choices
        st.session_state["answer_" + question["id"]] = None


def save_result(database, name):
    score = 0
    answers = {}

    for question in st.session_state.quiz_questions:
        selected = st.session_state.get("answer_" + question["id"])

        if selected:
            answer = selected.split(". ", 1)[1]
        else:
            answer = None

        answers[question["id"]] = answer

        if answer == question["answer"]:
            score += 1

    result = database.table("attempts").insert({
        "participant_name": name,
        "score": score,
        "total": 20
    }).execute().data[0]

    for question in st.session_state.quiz_questions:
        database.table("responses").insert({
            "attempt_id": result["id"],
            "question_id": question["id"],
            "topic": question["topic"],
            "is_correct": answers[question["id"]] == question["answer"]
        }).execute()

    st.session_state.finished = True
    st.session_state.score = score
    st.session_state.review = []

    for question in st.session_state.quiz_questions:
        st.session_state.review.append({
            "question": question["question"],
            "chosen": answers[question["id"]] or "No answer",
            "correct": question["answer"],
            "explain": question["explain"],
            "is_correct": answers[question["id"]] == question["answer"]
        })


def show_quiz(database):
    if not st.session_state.get("started", False):
        name = st.text_input("Enter your name")

        if st.button("Start quiz"):
            if name.strip() == "":
                st.warning("Please enter your name.")
            else:
                st.session_state.name = name.strip()
                start_quiz()
                st.rerun()

    elif not st.session_state.get("finished", False):
        st.write("Student:", st.session_state.name)

        with st.form("quiz_form"):
            for number, question in enumerate(st.session_state.quiz_questions, 1):
                st.subheader("Question " + str(number) + " - " + question["topic"])
                st.write(question["question"])

                choices = st.session_state.option_orders[question["id"]]
                labels = ["Option " + str(i + 1) + ". " + choice for i, choice in enumerate(choices)]

                st.radio(
                    "Choose your answer:",
                    labels,
                    key="answer_" + question["id"],
                    index=None
                )
                st.divider()

            submitted = st.form_submit_button("Submit answers")

        if submitted:
            missing = 0

            for question in st.session_state.quiz_questions:
                if not st.session_state.get("answer_" + question["id"]):
                    missing += 1

            if missing > 0:
                st.warning("Please answer all " + str(missing) + " remaining question(s).")
            else:
                save_result(database, st.session_state.name)
                st.rerun()

    else:
        st.success("Your score: " + str(st.session_state.score) + "/20")
        st.write("Your result has been saved.")

        with st.expander("Review answers"):
            for number, item in enumerate(st.session_state.review, 1):
                st.write(str(number) + ". " + item["question"])
                st.write("Your answer: " + item["chosen"])
                st.write("Correct answer: " + item["correct"])
                st.write(item["explain"])
                st.write("Correct" if item["is_correct"] else "Incorrect")
                st.divider()

        if st.button("Take another quiz"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()


def show_leaderboard(database):
    st.header("Leaderboard")
    rows = database.table("attempts").select(
        "participant_name,score,total,created_at"
    ).order("score", desc=True).order("created_at").limit(100).execute().data

    if len(rows) == 0:
        st.info("No quiz attempts yet.")
    else:
        for number, row in enumerate(rows, 1):
            st.write(
                str(number) + ". " + row["participant_name"] +
                " - " + str(row["score"]) + "/" + str(row["total"])
            )


def show_statistics(database):
    st.header("Question statistics")
    rows = database.table("responses").select(
        "question_id,topic,is_correct"
    ).execute().data

    if len(rows) == 0:
        st.info("Statistics will appear after the first completed quiz.")
        return

    for question in questions:
        correct = 0
        wrong = 0

        for row in rows:
            if row["question_id"] == question["id"]:
                if row["is_correct"]:
                    correct += 1
                else:
                    wrong += 1

        total = correct + wrong
        percent = 0

        if total > 0:
            percent = correct / total * 100

        st.subheader(question["id"].upper() + " - " + question["topic"])
        st.write(question["question"])
        st.write("Correct:", correct, "| Incorrect:", wrong, "| Attempts:", total)
        st.progress(int(percent))
        st.write(str(round(percent, 1)) + "% correct")
        st.divider()


def show_admin(database):
    st.header("Admin records")
    pin = st.secrets.get("ADMIN_PIN", "")
    entered_pin = st.text_input("Enter admin PIN", type="password")

    if pin == "":
        st.warning("Please set ADMIN_PIN in Streamlit Secrets.")
    elif entered_pin == pin:
        rows = database.table("attempts").select("*").order(
            "created_at", desc=True
        ).limit(500).execute().data

        st.write("Total records shown:", len(rows))

        if rows:
            st.dataframe(rows, use_container_width=True)
            csv_text = "participant_name,score,total,created_at\n"

            for row in rows:
                csv_text += (
                    '"' + row["participant_name"] + '",' +
                    str(row["score"]) + ',' +
                    str(row["total"]) + ',' +
                    str(row["created_at"]) + '\n'
                )

            st.download_button(
                "Download records",
                csv_text,
                "quiz_records.csv",
                "text/csv"
            )
    elif entered_pin:
        st.error("Incorrect PIN.")


def main():
    st.title("Grade 10 General Knowledge Quiz")
    st.write("20 questions: Mathematics, Science, English, Filipino, and ICT.")

    database = get_database()
    page = st.sidebar.radio(
        "Choose a page",
        ["Take the quiz", "Leaderboard", "Question statistics", "Admin records"]
    )

    if page == "Take the quiz":
        show_quiz(database)
    elif page == "Leaderboard":
        show_leaderboard(database)
    elif page == "Question statistics":
        show_statistics(database)
    else:
        show_admin(database)


main()

import random
from datetime import datetime, timezone

import streamlit as st
from supabase import create_client

st.set_page_config(page_title="Grade 10 General Knowledge Quiz", page_icon="📚", layout="centered")

QUESTIONS = [
    {'id': 'q01', 'topic': 'Mathematics', 'question': 'What is the value of 3² + 4²?', 'options': {'A': '25', 'B': '7', 'C': '12', 'D': '49'}, 'answer': 'A', 'explain': '3² = 9 and 4² = 16, so the sum is 25.'},
    {'id': 'q02', 'topic': 'Mathematics', 'question': 'Solve for x: 2x + 6 = 16.', 'options': {'A': '5', 'B': '4', 'C': '6', 'D': '11'}, 'answer': 'A', 'explain': 'Subtract 6 from both sides, then divide by 2: x = 5.'},
    {'id': 'q03', 'topic': 'Mathematics', 'question': 'What is the slope of the line through (1, 2) and (3, 6)?', 'options': {'A': '2', 'B': '4', 'C': '1/2', 'D': '3'}, 'answer': 'A', 'explain': 'Slope = (6 − 2) / (3 − 1) = 2.'},
    {'id': 'q04', 'topic': 'Mathematics', 'question': 'A triangle has a base of 10 cm and a height of 6 cm. What is its area?', 'options': {'A': '30 cm²', 'B': '60 cm²', 'C': '16 cm²', 'D': '26 cm²'}, 'answer': 'A', 'explain': 'Area = 1/2 × base × height = 30 cm².'},
    {'id': 'q05', 'topic': 'Science', 'question': 'Which part of the cell contains most of its genetic material?', 'options': {'A': 'Nucleus', 'B': 'Cell membrane', 'C': 'Cytoplasm', 'D': 'Ribosome'}, 'answer': 'A', 'explain': "The nucleus contains most of the cell's DNA."},
    {'id': 'q06', 'topic': 'Science', 'question': 'What is the chemical symbol for sodium?', 'options': {'A': 'Na', 'B': 'S', 'C': 'So', 'D': 'N'}, 'answer': 'A', 'explain': "Sodium's chemical symbol is Na."},
    {'id': 'q07', 'topic': 'Science', 'question': 'Which process allows plants to make food using sunlight?', 'options': {'A': 'Photosynthesis', 'B': 'Respiration', 'C': 'Digestion', 'D': 'Fermentation'}, 'answer': 'A', 'explain': 'Photosynthesis uses light energy to make glucose from carbon dioxide and water.'},
    {'id': 'q08', 'topic': 'Science', 'question': 'What force keeps planets in orbit around the Sun?', 'options': {'A': 'Gravity', 'B': 'Friction', 'C': 'Magnetism', 'D': 'Air resistance'}, 'answer': 'A', 'explain': "The Sun's gravitational attraction helps keep planets in orbit."},
    {'id': 'q09', 'topic': 'English', 'question': 'Which sentence uses the correct subject-verb agreement?', 'options': {'A': 'The list of names is on the desk.', 'B': 'The list of names are on the desk.', 'C': 'The list of names were on the desk.', 'D': 'The list of names be on the desk.'}, 'answer': 'A', 'explain': "The subject is the singular noun 'list,' so the verb is 'is.'"},
    {'id': 'q10', 'topic': 'English', 'question': 'What is the main purpose of a thesis statement in an essay?', 'options': {'A': "To present the essay's central claim", 'B': 'To list every source', 'C': 'To end the essay', 'D': 'To introduce a character'}, 'answer': 'A', 'explain': 'A thesis statement presents the main point or argument of an essay.'},
    {'id': 'q11', 'topic': 'English', 'question': "Which word is closest in meaning to 'reluctant'?", 'options': {'A': 'Unwilling', 'B': 'Excited', 'C': 'Certain', 'D': 'Careless'}, 'answer': 'A', 'explain': 'Reluctant means hesitant or unwilling to do something.'},
    {'id': 'q12', 'topic': 'English', 'question': 'Which is an example of a metaphor?', 'options': {'A': 'Time is a thief.', 'B': 'She runs like the wind.', 'C': 'The bell rang loudly.', 'D': 'The room is very cold.'}, 'answer': 'A', 'explain': "A metaphor directly compares two unlike things without using 'like' or 'as.'"},
    {'id': 'q13', 'topic': 'Filipino', 'question': 'Ano ang tawag sa salitang naglalarawan sa pangngalan o panghalip?', 'options': {'A': 'Pang-uri', 'B': 'Pandiwa', 'C': 'Pang-abay', 'D': 'Pang-ukol'}, 'answer': 'A', 'explain': 'Ang pang-uri ay salitang naglalarawan sa pangngalan o panghalip.'},
    {'id': 'q14', 'topic': 'Filipino', 'question': 'Alin ang halimbawa ng tambalang salita?', 'options': {'A': ' bahay-kubo', 'B': 'maganda', 'C': 'tumakbo', 'D': 'masaya'}, 'answer': 'A', 'explain': "Ang 'bahay-kubo' ay binubuo ng dalawang salitang pinagsama."},
    {'id': 'q15', 'topic': 'Filipino', 'question': 'Ano ang pangunahing layunin ng tekstong argumentatibo?', 'options': {'A': 'Manghikayat gamit ang mga dahilan at ebidensya', 'B': 'Magbigay lamang ng panuto', 'C': 'Magsalaysay ng kathang-isip', 'D': 'Maglarawan ng isang lugar'}, 'answer': 'A', 'explain': 'Nangangatwiran ang tekstong argumentatibo upang suportahan ang isang paninindigan.'},
    {'id': 'q16', 'topic': 'Filipino', 'question': 'Alin ang pangungusap na nasa aspektong naganap ng pandiwa?', 'options': {'A': 'Nag-aral si Ana kagabi.', 'B': 'Nag-aaral si Ana ngayon.', 'C': 'Mag-aaral si Ana bukas.', 'D': 'Nag-aaral na si Ana araw-araw.'}, 'answer': 'A', 'explain': "Ang 'nag-aral' ay nagpapakita ng kilos na natapos na."},
    {'id': 'q17', 'topic': 'ICT', 'question': 'What does CPU stand for?', 'options': {'A': 'Central Processing Unit', 'B': 'Computer Power Utility', 'C': 'Central Program User', 'D': 'Control Processing Unit'}, 'answer': 'A', 'explain': 'CPU stands for Central Processing Unit.'},
    {'id': 'q18', 'topic': 'ICT', 'question': 'Which of these is an example of an operating system?', 'options': {'A': 'Linux', 'B': 'Google Chrome', 'C': 'Microsoft Word', 'D': 'Adobe Photoshop'}, 'answer': 'A', 'explain': 'Linux is an operating system that manages computer hardware and software.'},
    {'id': 'q19', 'topic': 'ICT', 'question': 'What is the main purpose of a strong, unique password?', 'options': {'A': 'To help protect an account from unauthorized access', 'B': 'To make the screen brighter', 'C': 'To increase internet speed', 'D': 'To save battery power'}, 'answer': 'A', 'explain': 'A strong, unique password makes it harder for others to access an account.'},
    {'id': 'q20', 'topic': 'ICT', 'question': 'Which file extension is commonly used for a Python source file?', 'options': {'A': '.py', 'B': '.html', 'C': '.jpg', 'D': '.mp3'}, 'answer': 'A', 'explain': 'Python source code files commonly use the .py extension.'},
]

def get_db():
    url = st.secrets.get("SUPABASE_URL", "")
    key = st.secrets.get("SUPABASE_SERVICE_ROLE_KEY", "")
    if not url or not key:
        st.error("Database connection is not configured. Add SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY in the app secrets.")
        st.stop()
    return create_client(url, key)

def start_attempt():
    st.session_state.started = True
    st.session_state.order = random.sample(QUESTIONS, len(QUESTIONS))
    st.session_state.option_orders = {
        q["id"]: random.sample(list(q["options"].keys()), len(q["options"]))
        for q in QUESTIONS
    }

def submit_attempt(db, name):
    answers = {}
    score = 0
    for q in st.session_state.order:
        chosen = st.session_state.get(f"answer_{q['id']}")
        answers[q["id"]] = chosen
        if chosen == q["answer"]:
            score += 1

    attempt = db.table("attempts").insert({
        "participant_name": name.strip(),
        "score": score,
        "total": len(QUESTIONS),
    }).execute().data[0]

    response_rows = [{
        "attempt_id": attempt["id"],
        "question_id": q["id"],
        "topic": q["topic"],
        "is_correct": answers[q["id"]] == q["answer"],
    } for q in st.session_state.order]

    db.table("responses").insert(response_rows).execute()
    st.session_state.finished = True
    st.session_state.final_score = score
    st.session_state.review = [
        {"question": q["question"], "chosen": q["options"].get(answers[q["id"]], "No answer"),
         "correct": q["options"][q["answer"]], "is_correct": answers[q["id"]] == q["answer"],
         "explain": q["explain"]}
        for q in st.session_state.order
    ]

def main():
    st.title("📚 Grade 10 General Knowledge Quiz")
    st.caption("20 questions across Mathematics, Science, English, Filipino, and ICT · Questions and choices are shuffled for each new entry")

    db = get_db()
    page = st.sidebar.radio("Page", ["Take the quiz", "Leaderboard", "Question statistics", "Admin records"])

    if page == "Take the quiz":
        if not st.session_state.get("started") and not st.session_state.get("finished"):
            st.write("Enter your name to begin. Your score will appear on the shared leaderboard.")
            with st.form("start_form"):
                name = st.text_input("Participant name", max_chars=60)
                go = st.form_submit_button("Start quiz", use_container_width=True)
            if go:
                if not name.strip():
                    st.warning("Please enter your name.")
                else:
                    st.session_state.participant_name = name.strip()
                    start_attempt()
                    st.rerun()

        elif st.session_state.get("started") and not st.session_state.get("finished"):
            name = st.session_state.participant_name
            st.write(f"Participant: **{name}**")
            st.progress(0)
            with st.form("quiz_form"):
                for idx, q in enumerate(st.session_state.order, 1):
                    st.subheader(f"Question {idx} of {len(QUESTIONS)}")
                    st.write(q["question"])
                    shuffled = st.session_state.option_orders[q["id"]]
                    labels = [f"{letter}. {q['options'][letter]}" for letter in shuffled]
                    selected = st.radio("Choose one answer:", labels, key=f"answer_{q['id']}", index=None)
                    if selected:
                        st.session_state[f"answer_{q['id']}"] = selected.split(". ", 1)[0]
                    st.divider()
                submitted = st.form_submit_button("Submit answers", use_container_width=True)
            if submitted:
                missing = [q for q in st.session_state.order if not st.session_state.get(f"answer_{q['id']}")]
                if missing:
                    st.warning(f"Please answer all {len(missing)} remaining question(s).")
                else:
                    submit_attempt(db, name)
                    st.rerun()

        else:
            st.success(f"Your score: {st.session_state.final_score}/20")
            st.write("Your attempt has been saved to the shared leaderboard.")
            with st.expander("Review your answers"):
                for i, item in enumerate(st.session_state.review, 1):
                    st.markdown(f"**{i}. {item['question']}**")
                    st.write(f"Your answer: {item['chosen']}")
                    st.write(f"Correct answer: {item['correct']}")
                    st.write(item["explain"])
                    st.write("✓ Correct" if item["is_correct"] else "✗ Incorrect")
                    st.divider()
            if st.button("Take another attempt", use_container_width=True):
                for key in list(st.session_state.keys()):
                    del st.session_state[key]
                st.rerun()

    elif page == "Leaderboard":
        st.header("🏆 Leaderboard")
        rows = db.table("attempts").select("participant_name,score,total,created_at").order("score", desc=True).order("created_at").limit(100).execute().data
        if not rows:
            st.info("No quiz attempts yet.")
        else:
            for rank, row in enumerate(rows, 1):
                stamp = row.get("created_at", "")
                try:
                    stamp = datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone().strftime("%b %d, %Y %I:%M %p")
                except Exception:
                    pass
                st.write(f"**{rank}. {row['participant_name']}** — {row['score']}/{row['total']} · {stamp}")

    elif page == "Question statistics":
        st.header("Question statistics")
        rows = db.table("responses").select("question_id,topic,is_correct").execute().data
        if not rows:
            st.info("Statistics will appear after the first completed quiz.")
        else:
            by_id = {}
            for r in rows:
                item = by_id.setdefault(r["question_id"], {"topic": r["topic"], "correct": 0, "wrong": 0})
                item["correct" if r["is_correct"] else "wrong"] += 1
            for q in QUESTIONS:
                item = by_id.get(q["id"], {"topic": q["topic"], "correct": 0, "wrong": 0})
                total = item["correct"] + item["wrong"]
                pct = (item["correct"] / total * 100) if total else 0
                with st.container(border=True):
                    st.write(f"**{q['id'].upper()} · {q['topic']}**")
                    st.write(q["question"])
                    st.write(f"Correct: {item['correct']} · Incorrect: {item['wrong']} · Attempts: {total}")
                    st.progress(int(pct))
                    st.caption(f"{pct:.1f}% correct")

    else:
        st.header("Admin records")
        admin_pin = st.secrets.get("ADMIN_PIN", "")
        entered = st.text_input("Admin PIN", type="password")
        if not admin_pin:
            st.warning("Set ADMIN_PIN in your app secrets before using this page.")
        elif entered == admin_pin:
            attempts = db.table("attempts").select("*").order("created_at", desc=True).limit(500).execute().data
            st.write(f"Total attempts: **{len(attempts)}** (showing latest 500)")
            if attempts:
                st.dataframe(attempts, use_container_width=True, hide_index=True)
                csv = "participant_name,score,total,created_at\n" + "\n".join(
                    f'"{r["participant_name"]}",{r["score"]},{r["total"]},{r["created_at"]}' for r in attempts
                )
                st.download_button("Download attempt records (CSV)", csv, "quiz_attempts.csv", "text/csv")
        elif entered:
            st.error("Incorrect PIN.")

if __name__ == "__main__":
    main()




from flask import Flask, render_template, request
from database import get_connection
from learning_resources import LEARNING_RESOURCES

app = Flask(__name__)


# Job-wise Required Skills
JOB_SKILLS = {
    "Data Scientist": [
        "Python",
        "SQL",
        "Statistics",
        "Machine Learning",
        "Pandas",
        "NumPy",
        "Data Visualization"
    ],

    "Data Analyst": [
        "Python",
        "SQL",
        "Excel",
        "Statistics",
        "Power BI",
        "Pandas",
        "Data Visualization"
    ],

    "Web Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "Python",
        "SQL",
        "Git"
    ],

    "Python Developer": [
        "Python",
        "OOP",
        "SQL",
        "Git",
        "Flask",
        "APIs"
    ],

    "AI Engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "NumPy",
        "Pandas",
        "TensorFlow",
        "Statistics"
    ]
}


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Analyze Skills
@app.route("/analyze", methods=["GET", "POST"])
def analyze():

    if request.method == "POST":

        student_name = request.form["student_name"]
        target_job = request.form["target_job"]
        skills = request.form["skills"]

        # Convert entered skills into lowercase
        current_skills = [
            skill.strip().lower()
            for skill in skills.split(",")
            if skill.strip()
        ]

        # Get required skills
        required_skills = JOB_SKILLS.get(target_job, [])

        matched_skills = []
        missing_skills = []

        # Find Matched and Missing Skills
        for skill in required_skills:

            if skill.lower() in current_skills:
                matched_skills.append(skill)

            else:
                missing_skills.append(skill)

        # Calculate Match Percentage
        if len(required_skills) > 0:

            match_percentage = (
                len(matched_skills) /
                len(required_skills)
            ) * 100

        else:
            match_percentage = 0

        # Get Learning Materials for Missing Skills
        learning_materials = {}

        for skill in missing_skills:

            if skill in LEARNING_RESOURCES:
                learning_materials[skill] = LEARNING_RESOURCES[skill]

        # Save Result to MySQL Database
        connection = get_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO skill_analysis
        (
            student_name,
            target_job,
            current_skills,
            required_skills,
            missing_skills,
            match_percentage
        )
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            student_name,
            target_job,
            ", ".join(current_skills),
            ", ".join(required_skills),
            ", ".join(missing_skills),
            match_percentage
        )

        cursor.execute(query, values)

        connection.commit()

        cursor.close()
        connection.close()

        # Display Result and Learning Materials
        return render_template(
            "result.html",
            student_name=student_name,
            target_job=target_job,
            matched_skills=matched_skills,
            missing_skills=missing_skills,
            match_percentage=round(match_percentage, 2),
            learning_materials=learning_materials
        )

    return render_template("analyze.html")


# History Page
@app.route("/history")
def history():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM skill_analysis ORDER BY id DESC"
    )

    records = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "history.html",
        records=records
    )


# About Page
@app.route("/about")
def about():
    return render_template("about.html")


# Run Flask Application
if __name__ == "__main__":
    app.run(debug=True)

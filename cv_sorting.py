import os
import PyPDF2


def extract_text_from_pdf(file_path):
    text = ""

    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "

    return text.lower()


def sort_cvs_by_skills(folder, required_skills):
    results = []

    skills_list = [
        skill.strip().lower()
        for skill in required_skills.split(",")
        if skill.strip()
    ]

    if len(skills_list) == 0:
        return []

    for filename in os.listdir(folder):
        if filename.endswith(".pdf"):
            file_path = os.path.join(folder, filename)
            cv_text = extract_text_from_pdf(file_path)

            matched_skills = []
            missing_skills = []

            for skill in skills_list:
                if skill in cv_text:
                    matched_skills.append(skill)
                else:
                    missing_skills.append(skill)

            matched_count = len(matched_skills)
            percentage = round((matched_count / len(skills_list)) * 100, 2)

            results.append({
                "name": filename,
                "matched_count": matched_count,
                "total_skills": len(skills_list),
                "percentage": percentage,
                "matched_skills": ", ".join(matched_skills) if matched_skills else "None",
                "missing_skills": ", ".join(missing_skills) if missing_skills else "None"
            })

    results.sort(key=lambda x: x["percentage"], reverse=True)

    return results
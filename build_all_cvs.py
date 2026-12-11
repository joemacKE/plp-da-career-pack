from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle


def _wrap_line(text: str, max_chars: int) -> list[str]:
    words = text.split()
    if not words:
        return [""]
    lines: list[str] = []
    current = words[0]
    for word in words[1:]:
        candidate = f"{current} {word}"
        if len(candidate) <= max_chars:
            current = candidate
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return lines


def _render_cv(
    output_path: Path,
    headline: str,
    summary: str,
    skills: list[str],
    projects: list[tuple[str, str, list[str]]],
    experience: list[tuple[str, str, list[str]]],
    education: list[tuple[str, str]],
) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    left_x, right_x = 0.06, 0.94

    with PdfPages(output_path) as pdf:
        fig = plt.figure(figsize=(8.27, 11.69), dpi=150)  # A4 Portrait
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")
        fig.patch.set_facecolor("#FFFFFF")
        y = 0.95

        def new_page() -> None:
            nonlocal fig, ax, y
            pdf.savefig(fig)
            plt.close(fig)
            fig = plt.figure(figsize=(8.27, 11.69), dpi=150)
            ax = fig.add_axes([0, 0, 1, 1])
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.axis("off")
            fig.patch.set_facecolor("#FFFFFF")
            y = 0.95

        def ensure_space(needed: float) -> None:
            if y - needed < 0.055:
                new_page()

        def add_heading(title: str) -> None:
            nonlocal y
            ensure_space(0.045)
            y -= 0.014
            ax.text(left_x, y, title.upper(), color="#0F172A", fontsize=11, fontweight="bold", va="top")
            y -= 0.005
            ax.add_patch(Rectangle((left_x, y), right_x - left_x, 0.0016, facecolor="#0F172A", edgecolor="none"))
            y -= 0.012

        def add_paragraph(text: str, fontsize: float = 9.2, max_chars: int = 105) -> None:
            nonlocal y
            lines = _wrap_line(text, max_chars)
            ensure_space(len(lines) * 0.015 + 0.01)
            for line in lines:
                ax.text(left_x, y, line, color="#1E293B", fontsize=fontsize, va="top")
                y -= 0.0148

        def add_bullet(text: str, fontsize: float = 9.0, max_chars: int = 100) -> None:
            nonlocal y
            lines = _wrap_line(text, max_chars)
            ensure_space(len(lines) * 0.0145 + 0.006)
            ax.text(left_x + 0.01, y, "•", color="#0F172A", fontsize=fontsize, fontweight="bold", va="top")
            for idx, line in enumerate(lines):
                ax.text(left_x + 0.025, y - idx * 0.0142, line, color="#1E293B", fontsize=fontsize, va="top")
            y -= len(lines) * 0.0142 + 0.0035

        # Header
        ax.text(left_x, y, "JOSEPH MUGA OTIENO", color="#0F172A", fontsize=17.5, fontweight="bold", va="top")
        y -= 0.023
        ax.text(left_x, y, headline, color="#1E3A8A", fontsize=10.2, fontweight="bold", va="top")
        y -= 0.018
        ax.text(
            left_x,
            y,
            "Nairobi, Kenya  |  +254 708 610 290 / +254 796 120 276  |  josephmuga2020@gmail.com",
            color="#334155",
            fontsize=8.8,
            va="top",
        )
        y -= 0.015
        ax.text(
            left_x,
            y,
            "GitHub: github.com/joemacKE  |  Career Pack: github.com/joemacKE/plp-da-career-pack",
            color="#334155",
            fontsize=8.8,
            va="top",
        )
        y -= 0.01

        # Summary
        add_heading("Professional Summary")
        add_paragraph(summary)

        # Skills
        add_heading("Core Technical Skills")
        for s in skills:
            add_bullet(s)

        # Projects
        add_heading("Data Analytics & Engineering Projects")
        for proj_title, proj_meta, proj_bullets in projects:
            ensure_space(0.055)
            y -= 0.004
            ax.text(left_x, y, proj_title, color="#0F172A", fontsize=9.6, fontweight="bold", va="top")
            y -= 0.0145
            ax.text(left_x, y, proj_meta, color="#475569", fontsize=8.6, style="italic", va="top")
            y -= 0.0145
            for b in proj_bullets:
                add_bullet(b)

        # Experience
        add_heading("Experience")
        for role_title, role_meta, role_bullets in experience:
            ensure_space(0.05)
            y -= 0.003
            ax.text(left_x, y, role_title, color="#0F172A", fontsize=9.5, fontweight="bold", va="top")
            y -= 0.0145
            ax.text(left_x, y, role_meta, color="#475569", fontsize=8.6, style="italic", va="top")
            y -= 0.0145
            for b in role_bullets:
                add_bullet(b)

        # Education
        add_heading("Education & Certifications")
        for edu_title, edu_meta in education:
            ensure_space(0.032)
            ax.text(left_x, y, edu_title, color="#0F172A", fontsize=9.3, fontweight="bold", va="top")
            y -= 0.014
            ax.text(left_x, y, edu_meta, color="#475569", fontsize=8.6, va="top")
            y -= 0.016

        pdf.savefig(fig)
        plt.close(fig)

    return output_path


def main() -> None:
    education = [
        ("Power Learn Project (PLP) Africa — Data Analytics Track", "2026  |  Nairobi, Kenya"),
        ("ALX Africa — Software Development Certificate (Backend Engineering)", "Jan 2025 – Aug 2025  |  Nairobi, Kenya"),
        ("Kenyatta University — Bachelor of Information Technology", "Sep 2015 – Dec 2021  |  Nairobi, Kenya"),
    ]

    experience = [
        (
            "Freelance Virtual Assistant, Technical Operations & Academic Editor",
            "2025 – Present  |  Remote (International Clients)",
            [
                "Cleaned, structured, and analyzed multi-sheet datasets in Excel, Google Sheets, and Python, delivering formatted reports and operational trackers on deadline.",
                "Automated document-parsing and client-quoting workflows, reducing manual data-entry errors and improving response consistency.",
            ],
        )
    ]

    # 1. Assignment 6B Junior Data Analyst CV (1-page focused)
    da_cv = _render_cv(
        output_path=Path("cv/Joseph_Muga_CV.pdf"),
        headline="Junior Data Analyst | Python · SQL · pandas · Data Visualisation",
        summary=(
            "Analytical IT graduate combining Python/SQL data analysis (pandas, SciPy, SQLite, PostgreSQL) with "
            "backend data modeling and quality assurance. Experienced auditing messy transactional datasets, building "
            "cohort retention and RFM models, running hypothesis tests, and delivering clear stakeholder reports."
        ),
        skills=[
            "Data Analysis & Statistics: Python, pandas, NumPy, SciPy, Jupyter Notebooks, Hypothesis Testing, Cohort & RFM Analysis",
            "Databases & SQL: SQLite, PostgreSQL, JOINs, GROUP BY ... HAVING, CTEs, Window Functions, Relational Schema Design",
            "Visualisation & Reporting: Matplotlib, Seaborn, Microsoft Excel (openpyxl), Looker Studio",
            "Engineering & Governance: Git/GitHub, Data Quality Audits, PII Pseudonymisation (SHA-256), API & Data Validation",
        ],
        projects=[
            (
                "PesaPap Mobile Money Growth & Retention Capstone",
                "Python, SQL, SQLite, pandas, SciPy, Excel  |  github.com/joemacKE/plp-capstone-b-joseph-muga",
                [
                    "Audited and cleaned 4,000 user records and 18,000 raw transactions across 6 quality dimensions in Python and SQLite, filtering pre-signup anomalies, dropping direct PII, and applying salted SHA-256 pseudonymisation.",
                    "Authored commented SQL queries (JOINs, HAVING, CTEs, LAG, running totals) via pandas.read_sql and built monthly cohort retention heatmaps, RFM segments, and a chi-square test (alpha = 0.05) across 5 mobile-money products.",
                    "Packaged findings into an executive summary, 10-slide PDF deck, and multi-tab Excel stakeholder workbook with quantified repeat-usage lift scenarios.",
                ],
            ),
            (
                "Relational Database & API Data Integrity Projects (Gigs Economy & Event Management APIs)",
                "Python, Django, PostgreSQL, SQLite, Postman  |  github.com/joemacKE",
                [
                    "Designed relational schemas, validators, and database constraints in PostgreSQL and Django ORM across 6 workflow stages and 5x user-data scaling scenarios, preventing invalid records at ingestion.",
                    "Validated API payloads and edge cases using structured JSON test data, Postman, and automated unit tests.",
                ],
            ),
        ],
        experience=experience,
        education=education,
    )

    # 2. Full Hybrid Master CV (Data Analytics + Backend / Software Support Engineering)
    full_cv = _render_cv(
        output_path=Path("cv/Joseph_Muga_Full_Resume.pdf"),
        headline="Data Analyst & Backend Python Engineer | Python · SQL · Django · PostgreSQL · pandas",
        summary=(
            "Software-focused IT professional combining hands-on backend engineering (Python, Django, Django REST "
            "Framework, PostgreSQL) with end-to-end data analytics (SQL, pandas, SciPy, Jupyter, Excel). Experienced "
            "designing relational schemas, investigating API and data anomalies, building automated test and cleaning "
            "pipelines, and translating complex datasets into actionable stakeholder deliverables."
        ),
        skills=[
            "Data Analysis & Statistics: Python, pandas, NumPy, SciPy, Jupyter Notebooks, Cohort Retention, RFM, Hypothesis Testing",
            "Databases & SQL: PostgreSQL, SQLite, Django ORM, Relational Modeling, CTEs, Window Functions, Data Validation",
            "Backend & API Engineering: Django, Django REST Framework (DRF), REST APIs, JWT/Token/Session Auth, RBAC, Pagination",
            "Testing, QA & Cloud: Pytest, unittest, Postman, JSON Test Data, Regression Testing, Git/GitHub, GitFlow, Render",
            "Visualisation & Governance: Matplotlib, Seaborn, Microsoft Excel (openpyxl), Looker Studio, PII Pseudonymisation",
        ],
        projects=[
            (
                "PesaPap Mobile Money Growth & Retention Capstone",
                "Python, SQL, SQLite, pandas, SciPy, Excel  |  github.com/joemacKE/plp-capstone-b-joseph-muga",
                [
                    "Audited and cleaned 4,000 user records and 18,000 raw transactions across 6 data-quality dimensions, removing duplicates, enforcing temporal validity, dropping raw PII, and applying salted SHA-256 pseudonymisation.",
                    "Built a relational SQLite database and authored commented SQL queries (JOINs, HAVING, CTEs, LAG, running totals) alongside cohort retention heatmaps, RFM segments, and chi-square hypothesis tests.",
                    "Delivered a multi-tab Excel stakeholder workbook, executive summary, and 10-slide presentation deck.",
                ],
            ),
            (
                "Gigs Economy Backend Platform",
                "Python, Django, Django REST Framework, PostgreSQL, GitHub  |  April 2025 – Present",
                [
                    "Developed a freelance-management backend across 6 functional API areas covering clients, freelancers, orders, bidding, ratings, and payments.",
                    "Built a 6-stage order lifecycle with state validation, role-based permissions (JWT, session, token auth) for 2 user roles, pagination, and unit tests to prevent regressions.",
                ],
            ),
            (
                "Event Management System API",
                "Python, Django, Django REST Framework, PostgreSQL, Postman, Render  |  July 2025 – August 2025",
                [
                    "Built and deployed a RESTful event-management API on Render implementing 3 DRF view patterns (APIView, generic views, viewsets) and PostgreSQL relational constraints.",
                    "Implemented JWT authentication and permission classes, validating endpoints with Postman and JSON test payloads pre- and post-deployment.",
                ],
            ),
            (
                "Social Media REST API",
                "Python, Django, Django REST Framework, SQLite, GitHub  |  May 2025 – June 2025",
                [
                    "Developed and tested a REST API supporting accounts, posts, comments, and follow relationships, structuring Django ORM schemas to support a measured 5x increase in user data.",
                ],
            ),
        ],
        experience=experience,
        education=education,
    )

    print(f"Generated Assignment 6B CV: {da_cv}")
    print(f"Generated Full Hybrid CV:   {full_cv}")


if __name__ == "__main__":
    main()
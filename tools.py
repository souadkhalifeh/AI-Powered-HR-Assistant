def get_employee_details(employee_id: str) -> dict:
    employees = {
        "E12345": {"name": "Alice Johnson", "department": "Engineering", "role": "Senior Software Engineer"},
        "E67890": {"name": "Bob Smith",     "department": "Marketing",   "role": "Marketing Manager"},
        "E11111": {"name": "Carol Davis",   "department": "HR",          "role": "HR Specialist"},
        "E22222": {"name": "David Lee",     "department": "Finance",     "role": "Financial Analyst"},
        "E33333": {"name": "Eva Martinez",  "department": "Engineering", "role": "Data Scientist"},
    }
    if employee_id in employees:
        return {"employee_id": employee_id, **employees[employee_id]}
    return {"error": f"Employee with ID '{employee_id}' not found."}


def check_leave_balance(employee_id: str) -> dict:
    leave_balances = {
        "E12345": {"annual": 12, "sick": 5,  "personal": 2},
        "E67890": {"annual": 8,  "sick": 10, "personal": 1},
        "E11111": {"annual": 15, "sick": 3,  "personal": 3},
        "E22222": {"annual": 6,  "sick": 7,  "personal": 0},
        "E33333": {"annual": 10, "sick": 8,  "personal": 2},
    }
    if employee_id in leave_balances:
        balance = leave_balances[employee_id]
        return {
            "employee_id": employee_id,
            "remaining_annual_leave_days":   balance["annual"],
            "remaining_sick_leave_days":     balance["sick"],
            "remaining_personal_leave_days": balance["personal"],
        }
    return {"error": f"Leave balance for employee ID '{employee_id}' not found."}


def generate_interview_questions(job_role: str) -> list:
    questions_by_role = {
        "software engineer": [
            "Explain the difference between object-oriented and functional programming.",
            "What is the difference between REST and GraphQL?",
            "How do you approach debugging a production issue?",
            "Describe your experience with version control systems like Git.",
            "What design patterns have you used and when would you apply them?",
        ],
        "data scientist": [
            "Explain the bias-variance tradeoff.",
            "How do you handle missing data in a dataset?",
            "What is the difference between supervised and unsupervised learning?",
            "Describe a machine learning project you've worked on end-to-end.",
            "How would you evaluate the performance of a classification model?",
        ],
        "marketing manager": [
            "How do you measure the ROI of a marketing campaign?",
            "Describe your experience with digital marketing channels.",
            "How do you approach building a brand strategy from scratch?",
            "Tell me about a campaign you led that didn't go as planned. What did you learn?",
            "How do you align marketing goals with overall business objectives?",
        ],
        "financial analyst": [
            "Walk me through a discounted cash flow (DCF) analysis.",
            "How do you assess the financial health of a company?",
            "What financial modeling tools are you proficient in?",
            "How do you handle uncertainty when building financial forecasts?",
            "Describe your experience with budget planning and variance analysis.",
        ],
        "hr specialist": [
            "How do you handle a conflict between two employees?",
            "What strategies do you use for talent acquisition in a competitive market?",
            "How do you ensure compliance with labor laws and regulations?",
            "Describe your experience with performance management systems.",
            "How do you measure employee engagement and act on the results?",
        ],
    }

    normalized = job_role.lower().strip()
    for role_key, questions in questions_by_role.items():
        if role_key in normalized or normalized in role_key:
            return questions

    # Fallback for unrecognized roles
    return [
        f"Tell me about your background and experience relevant to the {job_role} role.",
        f"What do you consider the most important skill for a {job_role} and why?",
        f"Describe a challenging situation you faced as a {job_role} and how you resolved it.",
        "Where do you see yourself professionally in the next 3-5 years?",
        "Do you have any questions for us about the role or the company?",
    ]

import json
from datetime import datetime

# Map of startup name patterns to foundation year
STARTUP_FOUNDING_YEARS = {
    "krutrim": 2023,
    "sarvam ai": 2023,
    "rephrase.ai": 2019,
    "observe.ai": 2017,
    "niramai": 2016,
    "saarthi.ai": 2017,
    "haptik": 2013,
    "wysa": 2015,
    "mad street den": 2013,
    "aganitha": 2017,
    "cred": 2018,
    "razorpay": 2014,
    "swiggy": 2014,
    "zomato": 2008,
    "flipkart": 2007,
    "meesho": 2015,
    "nykaa": 2012,
    "inmobi": 2007,
    "ola": 2010,
    "freshworks": 2010,
    "dream11": 2008,
    "paytm": 2010,
    "phonepe": 2015,
    "unacademy": 2015,
    "byju's": 2011,
    "policybazaar": 2008,
    "vedantu": 2011,
    "pharmeasy": 2015,
    "upgrad": 2015,
    "glance": 2019
}

def parse_date(date_str):
    if not date_str:
        return None
    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except:
        return None

def is_honeypot(cand):
    """
    Examines a candidate profile for logically impossible timeline or skill duration anomalies.
    Returns: (is_honeypot_flag, list_of_reasons)
    """
    reasons = []
    
    claimed_exp = cand.get("profile", {}).get("years_of_experience", 0)
    history = cand.get("career_history", [])
    skills = cand.get("skills", [])
    education = cand.get("education", [])
    
    # Check 1: Job start dates vs startup foundation years
    for job in history:
        comp = job.get("company", "").lower()
        start = parse_date(job.get("start_date"))
        if start:
            for key, f_year in STARTUP_FOUNDING_YEARS.items():
                if key in comp:
                    if start.year < f_year:
                        reasons.append(f"Worked at {job['company']} starting in {start.year}, but company was founded in {f_year}")
                        
    # Check 2: Timeline conflicts within career history
    for job in history:
        start = parse_date(job.get("start_date"))
        end = parse_date(job.get("end_date"))
        if start and end and start > end:
            reasons.append(f"Job at {job['company']} has start date {job['start_date']} after end date {job['end_date']}")
            
        dur = job.get("duration_months", 0)
        if dur > 600: # 50 years is impossible for a single role in this dataset context
            reasons.append(f"Job at {job['company']} has an impossible duration of {dur} months")
            
    # Check 3: Skill duration anomalies
    for s in skills:
        skill_dur = s.get("duration_months", 0)
        # Check if skill duration exceeds total claimed experience (with a small buffer of 6 months)
        if skill_dur > (claimed_exp * 12 + 6):
            reasons.append(f"Skill '{s['name']}' duration of {skill_dur} months exceeds total experience of {claimed_exp} years")
            
        # Expert proficiency requires at least some experience (0 months is impossible)
        if s.get("proficiency") == "expert" and skill_dur == 0:
            reasons.append(f"Skill '{s['name']}' is listed as Expert but has 0 months duration")
            
    # Check 4: Expert in 5+ skills but very low total experience
    expert_skills = sum(1 for s in skills if s.get("proficiency") == "expert")
    if expert_skills >= 5 and claimed_exp < 1.0:
        reasons.append(f"Expert in {expert_skills} skills but has only {claimed_exp} years of total experience")
        
    # Check 5: Graduation year vs first job year
    grad_year = 9999
    for edu in education:
        if edu.get("end_year"):
            grad_year = min(grad_year, edu["end_year"])
            
    if grad_year != 9999 and history:
        first_job_year = 9999
        for job in history:
            start = parse_date(job.get("start_date"))
            if start:
                first_job_year = min(first_job_year, start.year)
        # If the candidate's first job started more than 6 years before they graduated, it's flagged
        if first_job_year < grad_year - 6:
            reasons.append(f"First job start year {first_job_year} is >6 years before graduation year {grad_year}")
            
    return len(reasons) > 0, reasons

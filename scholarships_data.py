"""
ScholarPath AI — Scholarship Catalog (Curated Sample Data)
All records in this catalog are structured demonstrations based on published
public scholarship schemes and official portals. Each entry provides direct
links to official verification websites.
"""

SAMPLE_SCHOLARSHIPS = [
    {
        "id": "nsp-central-sector",
        "name": "Central Sector Scheme of Scholarships for College and University Students",
        "provider": "Department of Higher Education, Ministry of Education (Govt. of India)",
        "award_amount": "₹12,000/yr (UG) to ₹20,000/yr (PG)",
        "award_type": "Merit-cum-Means",
        "level": ["Undergraduate", "Postgraduate"],
        "course_fields": ["All", "Engineering", "Medicine", "Arts", "Science", "Commerce"],
        "min_marks_percent": 80.0,
        "min_cgpa": 8.0,
        "max_annual_income": 450000,  # 4.5 Lakhs
        "eligible_categories": ["General", "OBC", "SC", "ST", "EWS"],
        "eligible_gender": "Any",
        "eligible_states": ["All"],
        "deadline": "2026-12-15",
        "deadline_label": "15 Dec 2026",
        "official_portal_url": "https://scholarships.gov.in/",
        "portal_name": "National Scholarship Portal (NSP)",
        "description": "Government scheme for students who scored above the 80th percentile in Class 12 board examinations and are enrolled in regular full-time undergraduate or postgraduate degrees.",
        "requirements_summary": [
            "Scored above 80th percentile in relevant stream in Class 12 board exam (~80%+)",
            "Gross annual parental income must not exceed ₹4,50,000 per annum",
            "Pursuing regular degree course recognized by AICTE/UGC",
            "Not availing any other government scholarship scheme"
        ],
        "required_documents": [
            "Class 12 Marksheet",
            "Income Certificate issued by competent Revenue Authority",
            "College/University Bonafide Student Certificate",
            "Bank Passbook linked to Aadhaar",
            "Aadhaar Card / ID Proof"
        ],
        "application_mode": "Online via NSP",
        "is_sample": True,
        "source_note": "Sample demo data referencing published guidelines on scholarships.gov.in."
    },
    {
        "id": "reliance-foundation-ug",
        "name": "Reliance Foundation Undergraduate Scholarship",
        "provider": "Reliance Foundation",
        "award_amount": "Up to ₹2,00,000 over degree duration",
        "award_type": "Merit-cum-Means",
        "level": ["Undergraduate"],
        "course_fields": ["All", "Engineering", "Technology", "Science", "Commerce", "Arts"],
        "min_marks_percent": 60.0,
        "min_cgpa": 6.0,
        "max_annual_income": 1500000,  # Preference < 2.5L, max 15L
        "eligible_categories": ["General", "OBC", "SC", "ST", "EWS"],
        "eligible_gender": "Any",
        "eligible_states": ["All"],
        "deadline": "2026-11-30",
        "deadline_label": "30 Nov 2026",
        "official_portal_url": "https://www.reliancefoundation.org/",
        "portal_name": "Reliance Foundation Scholarships Portal",
        "description": "Supports first-year undergraduate students enrolled in full-time degree programs across India, prioritizing students with family income under ₹2.5 Lakhs.",
        "requirements_summary": [
            "Must be an Indian citizen enrolled in 1st year full-time undergraduate degree",
            "Passed Class 12 with a minimum of 60% aggregate marks",
            "Household income up to ₹15 Lakhs (preference given to < ₹2.5 Lakhs)",
            "Mandatory online aptitude test participation"
        ],
        "required_documents": [
            "Class 10 and 12 Marksheets",
            "Bonafide certificate / College admission receipt",
            "Family Income proof (ITR / Salary slip / Tehsildar certificate)",
            "Disability certificate (if applicable)"
        ],
        "application_mode": "Online via Reliance Foundation Portal",
        "is_sample": True,
        "source_note": "Sample demo data referencing published Reliance Foundation scholarship criteria."
    },
    {
        "id": "aicte-pragati-girls",
        "name": "AICTE Pragati Scholarship Scheme for Girl Students",
        "provider": "All India Council for Technical Education (AICTE)",
        "award_amount": "₹50,000 per annum (Tuition + Contingency)",
        "award_type": "Women in STEM / Technical",
        "level": ["Undergraduate", "Diploma"],
        "course_fields": ["Engineering", "Technology", "Architecture", "Pharmacy"],
        "min_marks_percent": 60.0,
        "min_cgpa": 6.0,
        "max_annual_income": 800000,  # 8 Lakhs
        "eligible_categories": ["General", "OBC", "SC", "ST", "EWS"],
        "eligible_gender": "Female",
        "eligible_states": ["All"],
        "deadline": "2026-12-31",
        "deadline_label": "31 Dec 2026",
        "official_portal_url": "https://www.aicte-india.org/schemes/students-development-schemes/Pragati",
        "portal_name": "AICTE Pragati Portal / NSP",
        "description": "Empowers female students admitted to 1st year of technical degree or diploma programs in AICTE-approved institutions to pursue technical education.",
        "requirements_summary": [
            "Must be a female student admitted to 1st year Degree or Diploma course",
            "Institution must be AICTE approved",
            "Maximum 2 girls per family eligible",
            "Family annual income must not exceed ₹8,00,000 per annum"
        ],
        "required_documents": [
            "Class 10 and 12 / ITI Marksheet",
            "Annual Family Income Certificate",
            "Admission letter to AICTE-approved institution",
            "Tuition fee receipt",
            "Parental Declaration for single/two girl child"
        ],
        "application_mode": "Online via NSP / AICTE Portal",
        "is_sample": True,
        "source_note": "Sample demo data referencing published AICTE Pragati Scheme rules."
    },
    {
        "id": "nsp-post-matric-sc",
        "name": "Post Matric Scholarship for SC / ST Students",
        "provider": "Ministry of Social Justice & Empowerment (Govt. of India)",
        "award_amount": "Full Compulsory Fees + Maintenance Allowance",
        "award_type": "Social Welfare / Category Support",
        "level": ["Undergraduate", "Postgraduate", "Diploma", "PhD"],
        "course_fields": ["All", "Engineering", "Medicine", "Arts", "Science", "Commerce", "Law"],
        "min_marks_percent": 50.0,
        "min_cgpa": 5.0,
        "max_annual_income": 250000,  # 2.5 Lakhs
        "eligible_categories": ["SC", "ST"],
        "eligible_gender": "Any",
        "eligible_states": ["All"],
        "deadline": "2026-12-20",
        "deadline_label": "20 Dec 2026",
        "official_portal_url": "https://scholarships.gov.in/",
        "portal_name": "National Scholarship Portal",
        "description": "Centrally sponsored scheme providing financial assistance to Scheduled Caste and Scheduled Tribe students studying at post-matriculation or post-secondary level.",
        "requirements_summary": [
            "Must belong to Scheduled Caste (SC) or Scheduled Tribe (ST)",
            "Enrolled in recognized post-matric course (Class 11, 12, UG, PG, or PhD)",
            "Total family income from all sources not exceeding ₹2,50,000/year",
            "Valid caste certificate issued by an authorized government body"
        ],
        "required_documents": [
            "Government-authorized Caste Certificate",
            "Income Certificate issued by Tehsildar/Revenue Officer",
            "Previous qualifying exam marksheets",
            "College fee structure and admission bonafide",
            "Aadhaar-seeded bank account details"
        ],
        "application_mode": "Online via National Scholarship Portal or State Portal",
        "is_sample": True,
        "source_note": "Sample demo data referencing NSP Post-Matric SC/ST guidelines."
    },
    {
        "id": "inspire-she",
        "name": "INSPIRE Scholarship for Higher Education (SHE)",
        "provider": "Department of Science and Technology (DST), Govt. of India",
        "award_amount": "₹80,000 per annum (₹60,000 scholarship + ₹20,000 research project)",
        "award_type": "Pure Merit & Science Research",
        "level": ["Undergraduate", "Postgraduate"],
        "course_fields": ["Science", "Physics", "Chemistry", "Mathematics", "Biology", "Earth Sciences"],
        "min_marks_percent": 85.0,
        "min_cgpa": 8.5,
        "max_annual_income": None,  # No income ceiling
        "eligible_categories": ["General", "OBC", "SC", "ST", "EWS"],
        "eligible_gender": "Any",
        "eligible_states": ["All"],
        "deadline": "2027-01-15",
        "deadline_label": "15 Jan 2027",
        "official_portal_url": "https://online-inspire.gov.in/",
        "portal_name": "DST INSPIRE Online Portal",
        "description": "A flagship initiative of DST to attract talented youth to study basic and natural sciences at BSc, BS, Int. MSc/MS levels based on top 1% board ranking or national competitive exam ranks.",
        "requirements_summary": [
            "Top 1% rank in Class 12 board examination in science stream OR top ranks in JEE/NEET/KVPY",
            "Currently pursuing B.Sc, B.S., or Integrated M.Sc. in natural or basic sciences",
            "No parental income ceiling applies (pure merit)",
            "Must maintain minimum 60% or 7.0 CGPA throughout college to renew"
        ],
        "required_documents": [
            "Class 12 Advisory / Eligibility Note from Board",
            "Class 10 and 12 Board Marksheets",
            "College Endorsement / Bonafide Certificate",
            "SBI Bank Account Details linked with Aadhaar"
        ],
        "application_mode": "Online via DST INSPIRE Portal",
        "is_sample": True,
        "source_note": "Sample demo data referencing DST INSPIRE SHE guidelines."
    },
    {
        "id": "tata-trusts-means-grant",
        "name": "Tata Trusts Means and Merit Higher Education Grant",
        "provider": "Tata Trusts",
        "award_amount": "Partial tuition fee grant (30% to 80% of fees)",
        "award_type": "Need-based Grant",
        "level": ["Undergraduate", "Postgraduate"],
        "course_fields": ["All", "Engineering", "Medicine", "Science", "Arts", "Commerce"],
        "min_marks_percent": 70.0,
        "min_cgpa": 7.0,
        "max_annual_income": 400000,  # 4 Lakhs
        "eligible_categories": ["General", "OBC", "SC", "ST", "EWS"],
        "eligible_gender": "Any",
        "eligible_states": ["All"],
        "deadline": "2026-11-25",
        "deadline_label": "25 Nov 2026",
        "official_portal_url": "https://www.tatatrusts.org/",
        "portal_name": "Tata Trusts Education Portal",
        "description": "Financial assistance program for deserving and underprivileged students to ensure financial constraints do not interrupt higher academic pursuits.",
        "requirements_summary": [
            "Undergraduate or postgraduate student in recognized Indian university",
            "Minimum 70% or 7.0 CGPA in previous academic year",
            "Family annual income must be below ₹4,00,000",
            "Demonstrated genuine financial requirement"
        ],
        "required_documents": [
            "Previous two semesters' marksheets",
            "Current academic year fee receipt and fee structure",
            "ITR or Income certificate of all earning family members",
            "Electricity bill for current residence"
        ],
        "application_mode": "Online Application Form",
        "is_sample": True,
        "source_note": "Sample demo data referencing Tata Trusts Individual Grants programme."
    },
    {
        "id": "pmrf-doctoral",
        "name": "Prime Minister's Research Fellowship (PMRF)",
        "provider": "Ministry of Education (Govt. of India)",
        "award_amount": "₹70,000 – ₹80,000/month + ₹2,00,000/yr research grant",
        "award_type": "Doctoral Research Fellowship",
        "level": ["PhD"],
        "course_fields": ["Engineering", "Technology", "Science", "Mathematics"],
        "min_marks_percent": 80.0,
        "min_cgpa": 8.0,
        "max_annual_income": None,  # Merit only
        "eligible_categories": ["General", "OBC", "SC", "ST", "EWS"],
        "eligible_gender": "Any",
        "eligible_states": ["All"],
        "deadline": "2027-02-28",
        "deadline_label": "28 Feb 2027",
        "official_portal_url": "https://www.pmrf.in/",
        "portal_name": "PMRF Official Portal",
        "description": "Prestigious fellowship designed for high-calibre doctoral students pursuing research in cutting-edge science and technology areas at premier IITs, IISc, IISERs, and central universities.",
        "requirements_summary": [
            "Direct or lateral entry into PhD at eligible PMRF granting institutions (IITs, IISc, etc.)",
            "Minimum CGPA of 8.0/10 in qualifying degree (or top gate score)",
            "Strong research proposal and faculty recommendation",
            "No family income restrictions"
        ],
        "required_documents": [
            "Full academic transcripts (UG & PG)",
            "PMRF Research Proposal & Statement of Purpose",
            "Letters of Recommendation from faculty",
            "GATE / CEED scorecard or national exam qualification"
        ],
        "application_mode": "Nomination through PMRF Host Institution",
        "is_sample": True,
        "source_note": "Sample demo data referencing published PMRF eligibility regulations."
    },
    {
        "id": "karnataka-ssp-postmatric",
        "name": "Karnataka State Scholarship Portal (SSP) Post-Matric",
        "provider": "Government of Karnataka (Social Welfare / Backward Classes Dept)",
        "award_amount": "Tuition Reimbursement + Monthly Maintenance",
        "award_type": "State Domicile Welfare",
        "level": ["Undergraduate", "Postgraduate", "Diploma"],
        "course_fields": ["All", "Engineering", "Medicine", "Arts", "Science", "Commerce"],
        "min_marks_percent": 50.0,
        "min_cgpa": 5.0,
        "max_annual_income": 250000,  # 2.5L for Cat-1/SC/ST, varying for 2A/2B
        "eligible_categories": ["SC", "ST", "OBC", "EWS"],
        "eligible_gender": "Any",
        "eligible_states": ["Karnataka"],
        "deadline": "2026-12-10",
        "deadline_label": "10 Dec 2026",
        "official_portal_url": "https://ssp.postmatric.karnataka.gov.in/",
        "portal_name": "Karnataka State Scholarship Portal (SSP)",
        "description": "Comprehensive scholarship portal providing financial aid and fee concessions to post-matric students holding Karnataka state domicile.",
        "requirements_summary": [
            "Must be a bonafide resident of Karnataka (Karnataka Domicile)",
            "Family annual income ceiling as per department criteria (generally <= ₹2.5L)",
            "Student must have a valid Kutumba ID and Aadhaar-seeded bank account",
            "Enrolled in recognized higher education institution in Karnataka"
        ],
        "required_documents": [
            "Kutumba Family ID",
            "Caste and Income Certificate (RD Number)",
            "College Registration / Bonafide Number",
            "Hostel Stay Certificate (if availing hostel allowance)"
        ],
        "application_mode": "Online via Karnataka SSP Portal",
        "is_sample": True,
        "source_note": "Sample demo data referencing Karnataka SSP Post-Matric guidelines."
    },
    {
        "id": "mahadbt-postmatric",
        "name": "Maharashtra MahaDBT Post-Matric Scholarship Scheme",
        "provider": "Government of Maharashtra (Social Justice & VJNT Dept)",
        "award_amount": "Tuition & Exam Fee Waiver + Maintenance",
        "award_type": "State Domicile Welfare",
        "level": ["Undergraduate", "Postgraduate", "Diploma"],
        "course_fields": ["All", "Engineering", "Medicine", "Commerce", "Arts", "Science"],
        "min_marks_percent": 50.0,
        "min_cgpa": 5.0,
        "max_annual_income": 300000,  # 3 Lakhs
        "eligible_categories": ["SC", "ST", "OBC", "EWS"],
        "eligible_gender": "Any",
        "eligible_states": ["Maharashtra"],
        "deadline": "2026-12-15",
        "deadline_label": "15 Dec 2026",
        "official_portal_url": "https://mahadbt.maharashtra.gov.in/",
        "portal_name": "MahaDBT Scholarship Portal",
        "description": "Direct Benefit Transfer portal for students holding Maharashtra domicile enrolled in authorized post-matriculation educational courses.",
        "requirements_summary": [
            "Must be a permanent resident / domicile of Maharashtra",
            "Caste certificate issued by Maharashtra competent authority",
            "Family income ceiling under ₹2.5L – ₹3L per annum",
            "Passed previous year qualifying examination"
        ],
        "required_documents": [
            "Maharashtra Domicile Certificate",
            "Tahshildar Income Certificate",
            "Caste Certificate & Caste Validity Certificate",
            "College Bonafide and CAP Allotment letter"
        ],
        "application_mode": "Online via MahaDBT Portal",
        "is_sample": True,
        "source_note": "Sample demo data referencing Maharashtra MahaDBT guidelines."
    },
    {
        "id": "adobe-women-tech",
        "name": "Adobe India Women-in-Technology Scholarship",
        "provider": "Adobe Systems India",
        "award_amount": "Full tuition for remaining course + Adobe Internship",
        "award_type": "Women in STEM / Corporate",
        "level": ["Undergraduate", "Postgraduate"],
        "course_fields": ["Engineering", "Computer Science", "Information Technology", "AI/ML"],
        "min_marks_percent": 75.0,
        "min_cgpa": 7.5,
        "max_annual_income": None,  # Merit only
        "eligible_categories": ["General", "OBC", "SC", "ST", "EWS"],
        "eligible_gender": "Female",
        "eligible_states": ["All"],
        "deadline": "2027-01-20",
        "deadline_label": "20 Jan 2027",
        "official_portal_url": "https://www.adobe.com/careers/university/scholarships.html",
        "portal_name": "Adobe University Programs Portal",
        "description": "Recognizes outstanding female students pursuing computer science and engineering degrees in India, with tuition support and mentorship from Adobe researchers.",
        "requirements_summary": [
            "Female student identifying as a woman",
            "Currently enrolled in B.Tech / B.E. / M.Tech in Computer Science or related IT field",
            "Strong academic record and demonstrable programming / project portfolio",
            "Passion for technology and leadership potential"
        ],
        "required_documents": [
            "Current Resume / CV with GitHub profile",
            "Academic Transcripts",
            "Essay responses on technology and innovation",
            "Letters of Recommendation from professors"
        ],
        "application_mode": "Online via Adobe Careers Portal",
        "is_sample": True,
        "source_note": "Sample demo data referencing Adobe Women-in-Tech public announcement."
    },
    {
        "id": "daad-germany-study",
        "name": "DAAD Master Studies Scholarship for All Academic Disciplines",
        "provider": "German Academic Exchange Service (DAAD)",
        "award_amount": "€934/month + Travel Allowance + Health Insurance",
        "award_type": "International Master's Fellowship",
        "level": ["Postgraduate"],
        "course_fields": ["All", "Engineering", "Science", "Humanities", "Economics"],
        "min_marks_percent": 70.0,
        "min_cgpa": 7.0,
        "max_annual_income": None,  # Merit only
        "eligible_categories": ["General", "OBC", "SC", "ST", "EWS"],
        "eligible_gender": "Any",
        "eligible_states": ["All"],
        "deadline": "2026-11-15",
        "deadline_label": "15 Nov 2026",
        "official_portal_url": "https://www.daad.de/en/studying-in-germany/scholarships/",
        "portal_name": "DAAD Official Scholarship Database",
        "description": "Enables international graduates with a first university degree to continue education in Germany with a postgraduate master's course.",
        "requirements_summary": [
            "Completed bachelor's degree typically no longer than 6 years ago",
            "Admission or application to a state-recognized German higher education institution",
            "Proof of language proficiency (English or German depending on chosen master's)",
            "Comprehensive motivation letter and detailed study project"
        ],
        "required_documents": [
            "Bachelor's Degree Certificate and Grade Transcripts",
            "DAAD Application Form & Tabular CV",
            "Letter of Motivation (1-3 pages)",
            "University admission letter or proof of application",
            "Language certificate (IELTS / TOEFL / TestDaF)"
        ],
        "application_mode": "Online via DAAD Portal",
        "is_sample": True,
        "source_note": "Sample demo data referencing DAAD international scholarship terms."
    },
    {
        "id": "chevening-uk-scholarship",
        "name": "Chevening UK Government Scholarship",
        "provider": "UK Foreign, Commonwealth & Development Office (FCDO)",
        "award_amount": "Full Tuition + Monthly Living Stipend + Return Flights",
        "award_type": "International Master's Fellowship",
        "level": ["Postgraduate"],
        "course_fields": ["All", "Public Policy", "International Relations", "Science", "Law", "Tech"],
        "min_marks_percent": 65.0,
        "min_cgpa": 6.5,
        "max_annual_income": None,  # Merit and leadership
        "eligible_categories": ["General", "OBC", "SC", "ST", "EWS"],
        "eligible_gender": "Any",
        "eligible_states": ["All"],
        "deadline": "2026-11-10",
        "deadline_label": "10 Nov 2026",
        "official_portal_url": "https://www.chevening.org/",
        "portal_name": "Chevening Official Portal",
        "description": "The UK government's global scholarship programme offering emerging leaders the opportunity to pursue a one-year master's degree at any UK university.",
        "requirements_summary": [
            "Citizen of a Chevening-eligible country (including India)",
            "Undergraduate degree equivalent to upper second-class 2:1 honours",
            "Minimum 2 years (2,800 hours) of demonstrable work/volunteer experience",
            "Unconditional offer from at least one eligible UK master's course"
        ],
        "required_documents": [
            "Bachelor's Degree Transcripts & Degree Certificate",
            "Four comprehensive essays (Leadership, Networking, Studying in UK, Career Plan)",
            "Two professional or academic references",
            "Valid Passport"
        ],
        "application_mode": "Online via Chevening Central Portal",
        "is_sample": True,
        "source_note": "Sample demo data referencing published Chevening UK guidelines."
    }
]

# Quick lookup dictionary by ID
SCHOLARSHIPS_BY_ID = {s["id"]: s for s in SAMPLE_SCHOLARSHIPS}

OFFICIAL_PORTALS = [
    {
        "name": "National Scholarship Portal (NSP)",
        "tag": "Central & State Government",
        "description": "The central digital gateway for all Govt of India scholarship schemes across ministries.",
        "url": "https://scholarships.gov.in/",
        "icon": "🏛️"
    },
    {
        "name": "Karnataka SSP (Post-Matric)",
        "tag": "Karnataka State",
        "description": "State Scholarship Portal for higher education fee reimbursement and social welfare allowances.",
        "url": "https://ssp.postmatric.karnataka.gov.in/",
        "icon": "🎓"
    },
    {
        "name": "Maharashtra MahaDBT",
        "tag": "Maharashtra State",
        "description": "Direct Benefit Transfer portal for students domiciled in Maharashtra across departments.",
        "url": "https://mahadbt.maharashtra.gov.in/",
        "icon": "📜"
    },
    {
        "name": "AICTE Student Schemes",
        "tag": "Technical & Engineering",
        "description": "National council portal hosting Pragati, Saksham, and Swanath student fellowship initiatives.",
        "url": "https://www.aicte-india.org/",
        "icon": "⚙️"
    },
    {
        "name": "DST INSPIRE Portal",
        "tag": "Pure Science & Research",
        "description": "Department of Science and Technology platform for SHE, Fellowship, and Faculty awards.",
        "url": "https://online-inspire.gov.in/",
        "icon": "🔬"
    },
    {
        "name": "Reliance Foundation Scholarships",
        "tag": "Corporate Philanthropy",
        "description": "Undergraduate and postgraduate scholarship programs supporting inclusive higher education.",
        "url": "https://www.reliancefoundation.org/",
        "icon": "🌟"
    },
    {
        "name": "DAAD Germany Database",
        "tag": "International Education",
        "description": "Official German Academic Exchange Service database for scholarships and research grants in Germany.",
        "url": "https://www.daad.de/en/studying-in-germany/scholarships/",
        "icon": "✈️"
    },
    {
        "name": "Chevening UK Awards",
        "tag": "International Master's",
        "description": "UK Government global scholarship programme for one-year master's degrees at UK universities.",
        "url": "https://www.chevening.org/",
        "icon": "🌍"
    }
]

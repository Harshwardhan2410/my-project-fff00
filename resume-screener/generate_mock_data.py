import os
import json

BASE_DIR = r"c:\Users\harsh\New folder\resume-screener\backend\data"
ROLES_DIR = os.path.join(BASE_DIR, "roles")
RESUMES_DIR = os.path.join(BASE_DIR, "resumes")

os.makedirs(ROLES_DIR, exist_ok=True)
os.makedirs(RESUMES_DIR, exist_ok=True)

# 1. Generate Roles
roles = [
    {
        "id": "frontend_engineer",
        "title": "Senior Frontend Engineer",
        "description": "We are looking for a Senior Frontend Engineer to build high-performance, beautiful user interfaces. You should have deep expertise in React, Next.js, and modern CSS (Tailwind, Vanilla CSS). Strong focus on accessibility and web performance is required. 5+ years of experience expected."
    },
    {
        "id": "product_manager",
        "title": "Technical Product Manager",
        "description": "Seeking a Technical Product Manager to lead our core platform team. You will define the roadmap, write technical PRDs, and work closely with engineering. Must have a strong technical background (CS degree or engineering experience) and proven track record of shipping B2B SaaS products. 4+ years of product management experience."
    },
    {
        "id": "data_scientist",
        "title": "Machine Learning Engineer",
        "description": "Looking for an ML Engineer to build our AI assessment models. Requirements include Python, PyTorch/TensorFlow, and experience deploying models to production using FastAPI/Docker. Familiarity with LLMs (OpenAI, Gemini) is a strong plus. 3+ years experience required."
    }
]

for role in roles:
    with open(os.path.join(ROLES_DIR, f"{role['id']}.txt"), "w") as f:
        f.write(f"Title: {role['title']}\n\n{role['description']}")

# 2. Generate Resumes
resumes = [
    {
        "id": "cand_01",
        "name": "Aditi Sharma",
        "text": "Aditi Sharma\n\nExperience:\n- Senior React Developer at TechCorp (2018-Present). Built a highly scalable internal dashboard using Next.js and TailwindCSS. Improved load times by 40%.\n- Web Developer at WebSolutions (2015-2018). HTML/JS/CSS heavy projects.\n\nSkills: React, Next.js, JavaScript, TypeScript, CSS, UX Design.\nEducation: BS Computer Science, State University."
    },
    {
        "id": "cand_02",
        "name": "Rohan Desai",
        "text": "Rohan Desai\n\nExperience:\n- Product Manager at SaaS Inc (2019-Present). Led the launch of 3 major features resulting in $2M ARR lift. Authored detailed PRDs.\n- Software Engineer at SaaS Inc (2016-2019). Transitioned to PM after understanding the technical stack deeply.\n\nSkills: Product Strategy, Agile, Jira, Technical Writing, Python.\nEducation: MS Computer Science."
    },
    {
        "id": "cand_03",
        "name": "Kabir Chopra",
        "text": "Kabir Chopra\n\nExperience:\n- Senior ML Engineer at AI-Startup (2020-Present). Deployed GenAI models using PyTorch and FastAPI. Handled model inference scaling with Docker/Kubernetes.\n- Data Scientist at DataCo (2017-2020). Built predictive models for churn.\n\nSkills: Python, PyTorch, LLMs, Docker, FastAPI, SQL.\nEducation: PhD Machine Learning."
    },
    {
        "id": "cand_04",
        "name": "Divya Nair",
        "text": "Divya Nair\n\nExperience:\n- Graphic Designer (2015-Present). Created brand identities and marketing materials.\n- Freelance Illustrator.\n\nSkills: Adobe Photoshop, Illustrator, Figma, UI/UX.\nEducation: BA Fine Arts."
    },
    {
        "id": "cand_05",
        "name": "Arjun Iyer",
        "text": "Arjun Iyer\n\nExperience:\n- Frontend Engineer at StartupX (2021-Present). React and Vue developer. Worked on building consumer facing mobile-responsive web apps.\n- Junior Web Dev (2020-2021).\n\nSkills: JavaScript, Vue.js, React, HTML, CSS."
    },
    {
        "id": "cand_06",
        "name": "Fatima Sheikh",
        "text": "Fatima Sheikh\n\nExperience:\n- Associate PM at eCommBase (2021-Present). Managed backlog for the mobile app team. Great at user interviews and wireframing.\n- Marketing Coordinator (2018-2021).\n\nSkills: UX Research, Product Management, Marketing, Trello."
    },
    {
        "id": "cand_07",
        "name": "Gaurav Mistry",
        "text": "Gaurav Mistry\n\nExperience:\n- Backend Developer at BankCorp (2014-Present). Writing enterprise Java applications, managing Oracle databases.\n\nSkills: Java, Spring Boot, Oracle, SQL, Git."
    },
    {
        "id": "cand_08",
        "name": "Harini Rao",
        "text": "Harini Rao\n\nExperience:\n- Data Analyst (2019-Present). Creating dashboards in Tableau, writing complex SQL queries to find business insights.\n- Business Analyst (2017-2019).\n\nSkills: SQL, Tableau, Python (Pandas), Excel."
    },
    {
        "id": "cand_09",
        "name": "Ishaan Kapoor",
        "text": "Ishaan Kapoor\n\nExperience:\n- Technical Program Manager (2016-Present). Overseeing massive cross-functional engineering programs. Strong understanding of distributed systems.\n- Systems Engineer (2010-2016).\n\nSkills: Program Management, Distributed Systems, C++, AWS."
    },
    {
        "id": "cand_10",
        "name": "Jyoti Menon",
        "text": "Jyoti Menon\n\nExperience:\n- Machine Learning Researcher (2022-Present). Publishing papers on Large Language Models and fine-tuning techniques. Building POCs with PyTorch and HuggingFace.\n\nSkills: PyTorch, HuggingFace, Python, NLP.\nEducation: MS Data Science."
    },
    {
        "id": "cand_11",
        "name": "Aarav Patel",
        "text": "Aarav Patel\n\nExperience:\n- Senior Frontend Engineer at Flipkart, Bangalore (2019-Present). Led the migration of the core mobile web app to React and Next.js, improving Core Web Vitals by 30%.\n- Software Engineer at TCS, Pune (2016-2019). Developed enterprise web solutions using Vue.js and Java.\n\nSkills: React, Next.js, Redux, TailwindCSS, JavaScript, TypeScript.\nEducation: B.Tech in Computer Science, IIT Bombay."
    },
    {
        "id": "cand_12",
        "name": "Priya Sharma",
        "text": "Priya Sharma\n\nExperience:\n- Product Manager at Zomato, Gurgaon (2020-Present). Managed the launch of a new subscription model leading to a 15% increase in user retention. Worked closely with engineering on API integrations.\n- Business Analyst at Wipro (2017-2020). Gathered requirements for B2B SaaS products.\n\nSkills: Product Strategy, Agile, Jira, A/B Testing, SQL, Python.\nEducation: MBA from IIM Ahmedabad."
    },
    {
        "id": "cand_13",
        "name": "Rahul Verma",
        "text": "Rahul Verma\n\nExperience:\n- Machine Learning Engineer at Ola Cabs, Bangalore (2021-Present). Designed and deployed pricing models using PyTorch. Productionized models using FastAPI, Docker, and Kubernetes.\n- Data Analyst at Mu Sigma (2018-2021). Performed large-scale data analysis and visualization.\n\nSkills: Python, PyTorch, TensorFlow, FastAPI, Docker, Kubernetes, LLMs.\nEducation: M.Tech in Artificial Intelligence, IIIT Hyderabad."
    },
    {
        "id": "cand_14",
        "name": "Ananya Gupta",
        "text": "Ananya Gupta\n\nExperience:\n- UX Designer at Swiggy, Bangalore (2018-Present). Created wireframes and high-fidelity prototypes for the delivery partner app. Conducted extensive user research in Tier-2 Indian cities.\n- Graphic Designer at Infosys (2015-2018).\n\nSkills: Figma, Adobe XD, User Research, Wireframing, UI/UX Design.\nEducation: Bachelor of Design, NIFT Delhi."
    },
    {
        "id": "cand_15",
        "name": "Vikram Singh",
        "text": "Vikram Singh\n\nExperience:\n- Senior Backend Engineer at Paytm, Noida (2016-Present). Built highly scalable payment APIs handling millions of transactions daily using Node.js and Go.\n- Software Developer at Cognizant, Chennai (2013-2016). Developed scalable microservices.\n\nSkills: Node.js, Go, PostgreSQL, Redis, Kafka, AWS.\nEducation: B.E. in Information Technology, BITS Pilani."
    }
]

for cand in resumes:
    with open(os.path.join(RESUMES_DIR, f"{cand['id']}.txt"), "w") as f:
        f.write(cand['text'])

print("Successfully generated 3 roles and 15 resumes.")

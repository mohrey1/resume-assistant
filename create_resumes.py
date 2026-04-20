from fs_tools import write_file

resumes = {
    "resumes/resume_john_doe.txt": """
Name: John Doe
Email: john.doe@email.com
Phone: +1-555-0101
Location: San Francisco, CA

SUMMARY
Experienced software engineer with 5 years of experience in Python and machine learning.
Passionate about building scalable AI systems and data pipelines.

SKILLS
- Python, Django, FastAPI
- Machine Learning, TensorFlow, PyTorch
- SQL, PostgreSQL, MongoDB
- Docker, Kubernetes, AWS

EXPERIENCE
Senior Software Engineer — TechCorp (2021-Present)
- Built ML pipeline processing 1M records daily using Python and Apache Spark
- Developed REST APIs using FastAPI serving 500k requests/day
- Led team of 4 engineers on AI recommendation engine

Software Engineer — StartupXYZ (2019-2021)
- Developed backend services in Python/Django
- Implemented data analytics dashboard using React and D3.js

EDUCATION
B.S. Computer Science — Stanford University (2019)

CERTIFICATIONS
- AWS Certified Solutions Architect
- Google Professional Data Engineer
""",

    "resumes/resume_jane_smith.txt": """
Name: Jane Smith
Email: jane.smith@email.com
Phone: +1-555-0102
Location: New York, NY

SUMMARY
Full stack developer with 4 years of experience specializing in React and Node.js.
Strong background in building responsive web applications and RESTful APIs.

SKILLS
- JavaScript, TypeScript, React, Angular
- Node.js, Express, GraphQL
- Python, Flask
- MySQL, Redis, Firebase

EXPERIENCE
Full Stack Developer — WebAgency (2022-Present)
- Built 10+ client websites using React and Angular
- Developed Node.js microservices architecture
- Integrated third party APIs including Stripe and Twilio

Junior Developer — FreelanceWork (2020-2022)
- Created responsive web applications for small businesses
- Worked with Python Flask for backend development

EDUCATION
B.Tech Information Technology — NYU (2020)

CERTIFICATIONS
- Meta Frontend Developer Certificate
- MongoDB Certified Developer
""",

    "resumes/resume_rahul_sharma.txt": """
Name: Rahul Sharma
Email: rahul.sharma@email.com
Phone: +91-98765-43210
Location: Bangalore, India

SUMMARY
DevOps engineer with 6 years of experience in cloud infrastructure and CI/CD pipelines.
Expert in AWS, GCP and containerization technologies.

SKILLS
- AWS, GCP, Azure
- Docker, Kubernetes, Terraform
- Python, Bash, Go
- Jenkins, GitHub Actions, ArgoCD

EXPERIENCE
Senior DevOps Engineer — Infosys (2021-Present)
- Managed cloud infrastructure for 50+ microservices on AWS
- Reduced deployment time by 60% using automated CI/CD pipelines
- Implemented Kubernetes cluster serving 2M daily users

DevOps Engineer — Wipro (2018-2021)
- Built Docker containerization strategy for legacy applications
- Automated infrastructure provisioning using Terraform and Python

EDUCATION
B.Tech Computer Science — IIT Bangalore (2018)

CERTIFICATIONS
- AWS Certified DevOps Engineer
- Certified Kubernetes Administrator
""",

    "resumes/resume_priya_patel.txt": """
Name: Priya Patel
Email: priya.patel@email.com
Phone: +91-87654-32109
Location: Mumbai, India

SUMMARY
Data scientist with 3 years of experience in machine learning and statistical analysis.
Proficient in Python, R and big data technologies.

SKILLS
- Python, R, SQL
- Machine Learning, Scikit-learn, XGBoost
- Data Visualization, Tableau, Power BI
- Spark, Hadoop, Hive

EXPERIENCE
Data Scientist — FinTech Solutions (2023-Present)
- Built fraud detection model using Python and XGBoost with 94% accuracy
- Developed customer churn prediction pipeline saving $2M annually
- Created interactive dashboards in Tableau for business stakeholders

Junior Data Analyst — Analytics Co (2021-2023)
- Performed statistical analysis on customer behavior data using R
- Built automated reporting system using Python scripts

EDUCATION
M.S. Data Science — IIT Bombay (2021)
B.S. Statistics — Mumbai University (2019)

CERTIFICATIONS
- Google Professional Data Analyst
- Tableau Desktop Specialist
""",

    "resumes/resume_amit_kumar.txt": """
Name: Amit Kumar
Email: amit.kumar@email.com
Phone: +91-76543-21098
Location: Delhi, India

SUMMARY
Backend engineer with 7 years of experience in Java and microservices architecture.
Strong expertise in system design and high performance applications.

SKILLS
- Java, Spring Boot, Hibernate
- Microservices, REST APIs, gRPC
- Python, Go
- Kafka, RabbitMQ, Redis
- MySQL, PostgreSQL, Cassandra

EXPERIENCE
Principal Backend Engineer — E-Commerce Giant (2020-Present)
- Architected microservices platform handling 10M transactions daily
- Led migration from monolith to microservices reducing latency by 40%
- Mentored team of 8 junior engineers

Senior Backend Engineer — Banking Corp (2017-2020)
- Built core banking APIs using Java Spring Boot
- Implemented real time payment processing system using Kafka
- Designed database schema for high volume transaction systems

EDUCATION
B.Tech Computer Science — Delhi University (2017)

CERTIFICATIONS
- Oracle Certified Java Professional
- AWS Certified Developer
"""
}

for filepath, content in resumes.items():
    result = write_file(filepath, content.strip())
    print(f"Created: {result['filepath']}")

print("\nAll resumes created successfully!")
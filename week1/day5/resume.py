import os 
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel,Field
load_dotenv()
import time 
my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("Api key kaha hai bhai ?")
client=Groq(api_key=my_api_key) #client is just a variable name okk
model="openai/gpt-oss-120b" # model is a keyword ... REMEMBER IT


job_description="""
Description
Are you passionate about solving complex engineering problems at massive scale? At Amazon, we are looking for driven, customer-obsessed Software Development Engineers to design, build, and operate scalable, reliable, and high-performance distributed systems that impact millions of customers worldwide.

As an SDE I, you will work alongside experienced engineers, product managers, and technical leaders to own features from initial design through deployment and operations. You will be expected to think deeply about architecture, write clean and maintainable code, and continuously raise the bar on engineering excellence.

Key Job Responsibilities
Design & Build: Develop, test, and deploy scalable software solutions and backend services using modern object-oriented languages.

End-to-End Ownership: Take full ownership of features—from gathering requirements and writing technical design documents to deployment, monitoring, and on-call support.

Collaboration: Work closely with cross-functional teams (Product, UX, QA, and senior engineers) to deliver high-quality customer experiences on schedule.

Operational Excellence: Participate in code reviews, troubleshoot production issues, perform root-cause analysis, and improve system reliability, latency, and scalability.

Continuous Improvement: Contribute to engineering best practices, automated testing, CI/CD pipelines, and documentation.

Basic Qualifications
Bachelor’s degree in Computer Science, Computer Engineering, or a related technical field (or equivalent practical experience).

0–2 years of non-internship professional software development experience (strong internship and project experience is also considered for new-grad roles).

Proficiency in at least one modern programming language such as Java, C++, Python, or C#.

Strong foundation in Computer Science fundamentals: object-oriented design, data structures, algorithm design, problem-solving, and complexity analysis.

Familiarity with version control systems (e.g., Git), Linux/Unix environments, and software development lifecycles.

Preferred Qualifications
Experience with distributed systems, microservices architecture, RESTful APIs, and relational/NoSQL databases (e.g., PostgreSQL, MySQL, DynamoDB).

Exposure to cloud computing platforms, particularly AWS (EC2, S3, Lambda, SQS, CloudWatch).

Experience with automated unit/integration testing, Docker, and CI/CD pipelines.

Strong verbal and written communication skills with the ability to work effectively in ambiguous environments.

Demonstrated alignment with Amazon’s Leadership Principles (especially Customer Obsession, Ownership, Bias for Action, and Dive Deep).

"""

class JobD(BaseModel):
    role:str
    required_skills:list[str]
    minimum_experiance:list[str]|None
    education_requirements:list[str]
    responsibilites:list[str]


job_dschema=JobD.model_json_schema()



# now messages 

# for system 
system_prompt=f"""
You are an expert HR assistant , your job is to analyze the job description and extract the following information in a structured format as per the Json schema provided below.
Schema: {job_dschema}
Important:
Do not add any extra information other than what is asked in the schema.
If information is not available in the list, please return empty list for that field. 
If minimum experience is not mentioned in the job description, please return null for that field.
"""

message_system={
    "role":"system",
    "content": system_prompt

}

#  for user

user_prompt=f"""

Analyse the following job description and extract the required information and return it in the structured format as per the schema provided above.
{job_description}



"""

mesage_user={
    "role":"user",
    "content":user_prompt
}

# resposnse 
response_format={
    "type":"json_object"

}
messages=[message_system,mesage_user] # messages is necessary to be a list but the name itself is just a veriable name and not a keyword

response=client.chat.completions.create(model=model,messages=messages,response_format=response_format)

answer=response.choices[0].message.content

raw_json=answer # still it is a string but we can convert it into a dictionary using json.loads() method

import json
data_file=json.loads(raw_json) # this will convert the string into a dictionary
job=JobD(**data_file) # this will convert the dictionary into a pydantic model object

# now this is what we wanted , it is of json format and we can access the data using dot notation




#NOW LETS COME TO PART 2 OF THE TASK 
# WHICH IS TO EXTRACT THINGS FROM THE RESUME 



# now lets define resume schema 

class MatchResult(BaseModel):
    candidate_name: str | None = None
    score: float = Field(description="Match percentage from 0 to 100")
    matching_skills: list[str] = []
    missing_skills: list[str] = []
    meets_min_experience: bool | None = None
    verdict: str





class Experiance(BaseModel):
    company:str | None=None
    role:str | None=None
    duration:str|None=None
    description:str |None=None
    skills_used:list[str]=[]



class Resume(BaseModel):
    name:str|None=None
    email:str|None=None
    phone:str|None=None
    total_experiance_years:float|None=None
    skills:list[str]=[]
    experiances:list[Experiance]=[]
    education:list[str]=[]
    certifications:list[str]=[]
    projects:list[str]=[]
    

resume_schema=Resume.model_json_schema() # this is a method of pydantic which will give us the schema of the model we created above


## NOW PART 3 

## NOW LETS PARSE THE RESUME AND EXTRACT THE INFORMATION FROM IT USING THE SCHEMA WE CREATED ABOVE



from pypdf import PdfReader
from docx import Document

def read_pdf(file_path):
    reader=PdfReader(file_path)
    text=""
    for page in reader.pages:
        page_text=page.extract_text()
        if page_text:
            text+=page_text+"\n"
    return text
def read_docx(file_path):
    doc=Document(file_path)
    text=""
    for para in doc.paragraphs:
        text+=para.text+"\n"

    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                text+=cell.text+"\n"
    return text


def read_resume(file_path):
    if file_path.suffix.lower()==".pdf":
        return read_pdf(file_path)
    elif file_path.suffix.lower()==".docx":
        return read_docx(file_path)
    else:
         raise ValueError("Unsupported file format. Please provide a PDF or DOCX file.")

# Lets do it now 
#****************************************************************


def parse_resume(resume_text):
    system_prompt = f"""
You are an expert resume parser.

Extract information from the resume based on its meaning,
not only based on exact section headings.

Different resumes may use different headings.

For example:
- Experience
- Professional Experience
- Work History
- Employment
- Internships

These may all contain relevant experience.

Skills may also appear in the skills section, work experience,
internships or projects.

Return ONLY valid JSON matching this schema:

{resume_schema}

Important rules:

1. Do not invent information.
2. If a value is not available, return null.
3. If a list has no information, return an empty list.
4. Include internships inside experiences.
5. Extract skills mentioned across the entire resume.
"""

    user_prompt = f"""
Parse the following resume:

{resume_text}
"""

    message_system = {
        "role": "system",
        "content": system_prompt,
    }
    message_user = {
        "role": "user",
        "content": user_prompt,
    }
    messages = [message_system, message_user]
    response_format = {
        "type": "json_object",
    }
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        response_format=response_format,
    )
    raw_output = response.choices[0].message.content
    data = json.loads(raw_output)
    resume=Resume(**data)
    return resume



# ***********************************************************************
resume_folder=Path("resumes") # this is the folder where we will keep all the resumes

#*************************************************************************

# for final scores 

def final_score(job,resume):

    match_schema=MatchResult.model_json_schema()
    prompt=f"""
    You are an expert HR assistant. Your task is to evaluate how well a candidate's resume matches a given job description.
    Job Description:
    {job.model_dump_json(indent=2)}

    Candidate Resume:
    {resume.model_dump_json(indent=2)}

    Return the json matching this schema .
    {match_schema}

    Give me : 
    (1) Candidate name 
    (2) Match percentage 0 to 100 
    (3) Matching skills 
    (4) Missing Important Skills 
    (5) Whether the candidate meets the minimum experience requirement or not
    (6) A short final Verdict
    
    keep the response concise and to the point. Do not add any extra information other than what is asked in the schema.
    """

    
    message={
        "role":"user",
        "content":prompt
    }
    responseformat={"type":"json_object"}

    response=client.chat.completions.create(
    model=model, messages=[message],response_format=responseformat)
    data=json.loads(response.choices[0].message.content)
    result=MatchResult(**data)
    return result


    
    









   






#**************************************************************************



all_results=[]
for file_path in resume_folder.iterdir():
    if file_path.suffix.lower() not in [".pdf",".docx"]:
        continue
    print("\n Processing ...", file_path.name)
    resume_text=read_resume(file_path)
    parsed_resume=parse_resume(resume_text)
    time.sleep(5)
    result=final_score(job,parsed_resume)
    time.sleep(5)
    print("Score : ",result.score)
    all_results.append(
       {
        "name":parsed_resume.name,
        "score":result.score,
        "details":result.model_dump()   # sahi
       }
    )
all_results.sort(key=lambda candidate: candidate["score"],reverse=True)
top_2 = all_results[:2]













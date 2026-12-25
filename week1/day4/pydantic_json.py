import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("api kaha h bhai ?")
# lets make a client first 
client=Groq(api_key=my_api_key) #client is just a variable name okk
# now lets provide a model 
model = "openai/gpt-oss-120b" # model is a keyword ... REMEMBER IT 


text="""Subject: Complaint Regarding Defective Electronics – Order #EL-948210

Customer Details:

Name: Rahul Sharma

Email: rahul.sharma@example.com

Phone: +91-9876543210

Message:

To the Customer Support Team,

I am writing to formally report a defect in an electronic item I recently purchased from your store/website on December 15, 2026.

Product Details:

Product Name: SonicBoom Pro Wireless Noise-Canceling Headphones (Model: SB-500)

Order Number: EL-948210

Purchase Date: December 15, 2026

Description of the Issue:
Since unboxing the headphones, I have experienced a persistent hardware issue. The left earcup produces a loud static buzzing sound whenever Active Noise Cancellation (ANC) is turned on, and the battery drains from 100% to 0% in less than 45 minutes—far below the advertised 20-hour battery life.

I have already attempted basic troubleshooting, including resetting the device and fully charging it using the included USB-C cable, but the problem remains unresolved.

As the product is well within the warranty and return period, I kindly request a replacement unit or a full refund to my original payment method. Please find my contact details listed above to coordinate the return pickup or further steps.

I look forward to a prompt resolution.

Sincerely,

Rahul Sharma

+91-9876543210

rahul.sharma@example.com"""





# lets structure it a bit 
from pydantic import BaseModel
class Ticket (BaseModel):
    name:str
    email:str
    phone:str
    issue:str
schema=Ticket.model_json_schema() # this is a method of pydantic which will give us the schema of the model we created above
response_format={
    "type":"json_object",
}

system_prompt=f"""

Return the personal information from the customer complaint in the following JSON schema format:
{schema}


"""
message_system={

   "role":"system",
   "content": system_prompt
    # sirf jo cheeze inverted comma me hain bs vahi keywords hain baki kuch bhi nhi
}







prompt=f"This is a customer complain kindly extract the personal info from this {text} " # prompt is also a variable name only 
role="user" # role is a variable name only 
# NOW Messanges 
 # message is a dictionary of prompt and role 
message={

   "role":role,
   "content": prompt
    # sirf jo cheeze inverted comma me hain bs vahi keywords hain baki kuch bhi nhi 

}







messages=[message_system,message] # messages is necessary to be a list but the name itself is just a veriable name and not a keyword 

response =client.chat.completions.create(model=model,
                                         messages=messages,response_format=response_format)
# print(response)
print("##############################################################")
answer=response.choices[0].message.content
print(answer)
print("##############################################################")

# isko padhte kaise hai 
import json 
raw_json = answer # this is a string
data_file=json.loads(answer) # this will convert the string into a dictionary
ticket=Ticket(**data_file) # this will convert the dictionary into a pydantic model
# what is the variable ticket represents ? it represents the pydantic model which we created above and we can access the attributes of the model using dot notation

print(ticket.name)
print(ticket.email)
print(ticket.phone)
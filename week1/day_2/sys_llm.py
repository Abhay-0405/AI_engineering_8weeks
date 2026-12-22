import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("api error found")
# lets make a client first 
client=Groq(api_key=my_api_key) #client is just a variable name okk
# now lets provide a model 
model = "openai/gpt-oss-120b" # model is a keyword ... REMEMBER IT 

role="user" # role is a variable name only 
prompt="suggest a food brand name for my company" # prompt is also a variable name only 
# NOW Messanges 
 # message is a dictionary of prompt and role 
message={

   "role":role,
   "content": prompt
    # sirf jo cheeze inverted comma me hain bs vahi keywords hain baki kuch bhi nhi 

}

# SYSTEM ROLE
message_system={

   "role":"system",
   "content": "you are a brand name generator who geneartes one word names "
    # sirf jo cheeze inverted comma me hain bs vahi keywords hain baki kuch bhi nhi
}

# TEMPERATURE BY DEFAULT IS 0 



messages=[message_system ,message] # messages is necessary to be a list but the name itself is just a veriable name and not a keyword 

response =client.chat.completions.create(model=model,
                                         messages=messages,temperature=1.5)
# print(response)
print("##############################################################")
answer=response.choices[0].message.content
print(answer)





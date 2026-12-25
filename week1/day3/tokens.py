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


prompt1="who is virat Kohli ? " 
prompt2="what is his wife's name ?  "
prompt3="what is his company name ?  "
prompts=[prompt1 , prompt2 , prompt3]


role="user" # role is a variable name only
# NOW Messanges 
 # message is a dictionary of prompt and role 

for prompt in prompts:
   message={
       

   "role":role,
   "content": prompt

   }
   messages=[message]
   response =client.chat.completions.create(model=model,
                                         messages=messages)
#    print(prompt)
#    print(response.choices[0].message.content)
   print("##############################################################")
   usage=response.usage
   print(f" for {prompt} -> Your prompt tokens are : {usage.prompt_tokens} and your completion tokens are : {usage.completion_tokens} and your total tokens are : {usage.total_tokens}")

   

 # messages is necessary to be a list but the name itself is just a variable name and not a keyword 


#print(response)
#print("##############################################################")
#answer=response.choices[0].message.content
#print(answer)





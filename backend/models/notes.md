ABOUT MODELS FOLDER

imp to understand what data we are going to use .
& relationships going to use between them

story name
, theme,
 first option- children[go left , go right ]

text
options:[] user can choose 

flow---
    X
   / \
  Y   Z
/  \ /  \
END----branching pattern


sqlalchemy---

its orm - object data model 
used to -mapp the data in to this python classes , so we dont need to write sql code
we use standrd python operations

ABOUT JOB.PY-
- stories take time to populate/create by LLM 
when someone SUBMITS a request tocreates a story , it will not directly right away .. first we will create a job 
JOB IS GOING TO REP. THE INTENT TO MAKE A STORY
like - in processing , is failed, is completes etc etc 


'''
frontend -> jobs
backend->returns a job 
frontend ask-> ask if job is done  
backend-> report the status of job 

if job is done , backend can sends a story 
''' 
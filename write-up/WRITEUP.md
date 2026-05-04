# Mini Project 1

**Submission checklist**
- [x] working local app
- [x] screenshot
- [x] 3 sample runs
- [x] one-page reflection on prompt quality and model limitations


Examples: 

1. Rerunning the Rewrite task without changing anything. 

![img.png](img.png)

The verbiage changes, but the contents stay the same. 

Each re-runs evolved the output.
During the first iterations of responses, the responses would contain several sentences. 
Later iterations produced longer, bullet pointed results.

2. Updating the system prompt
    Eg. "You are a three year old boy. Rewrite the following text for a three year old."

    This was interesting - I expected the results to be short and succinct, they were regularly paragraphs. 
    The output wrote sentences with new lines between each sentence, like a child's book.

    ![img_2.png](img_2.png)

    Another run with an age related system prompt read like a story as well - long winded, and very detailed results. 

![img_3.png](img_3.png)

Tone also changes the output - it appears in the format, but updated tone. 

it makes me curious what it's relying on the understand how to decide tone, verbiage, and sentence structure depending on age, and tone. 



![img_4.png](img_4.png)





3. Limitations 
Updating the Classify task with arbitrary prompt requests (return a list, return a checkbox), 
it would switch between Meeting Notes and Support Email

_return f"""Classify the following text into one list only:
Meeting Notes, Support Email, Policy / Procedure, Client Communication.
Return only the list._

Sometimes it ignores the system prompt in favor of the more details user prompt. 

When running the Extract task, even if there was a date in the user prompt it wouldn't use it as the due_date - 
i wonder how it classifies those details? unless it must expelicity say "due date" the user prompt for it to parse/extract that date. 

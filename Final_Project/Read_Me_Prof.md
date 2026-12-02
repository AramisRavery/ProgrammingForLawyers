I created this project to test how well this agent can help with criminal defense work. The AI will read the facts of an arrest, match them to the right Florida statutes, and predict how the case will turn out.

I decided to stick to real cases from Florida..."Florida Man" cases that are interesting and fun to read. I copied and pasted the relevant facts from the articles, blanked out the name of the Defendant, and hid the charges so the agent has to predict them on its own. Next, I uploaded the Florida statute(s) that the Defendant was charged with, along with decoy statutes so the agent has to apply the facts to the statutes and predict the arresting charges, and final outcome. 
    Note: for each statute upload, I ensured I uploaded the statute from the year in which the Defendant was arrested.

Essentially, the agent is a public defender. For each case, it reads a news article about a "Florda Man" arrest, looks through a folder of Florida statutes, and writes a memo with five sections:
    1. Facts; 2. Likely Charges (with statute numbers); 3. Elements Check; 4. Best Defense; and 5. Predicted Outcome (convicted, pled to a lesser charge, dropped, or acquitted).

Each case I chose has already been resolved in court, so each memo can be scored against the real-world outcome. The answer key is kept outside of the folder the agent has access to, so it is never able to see the real charges or outcome.

HOW THE AGENT WORKS:
    The agent has three tools it can call on its own:
        1. list_files (lists the files in a folder); 2. read_file (reads a file); 3. write_file (writes a file).
    The agent decides which tools to call and in what order. Typically the agent tool call should look like this: read the article, list the statutes folder, read each statute, and then write the memo in the Output folder.

HOW TO RUN THE AGENT:
    1. The User must manually change the code each time they want an output for a specific case. The changes that must be done are very minimal.
    2. Open agent.py
    3. Navigate to line 93, where the User will need to make two changes:
        1. Change the Case_# part of this to whichever case you want to run: "Data/Articles/Case_5.txt." Currently, this is accessing the Case 5 facts. For example, if you want it to read the facts of Case 1, change this part to "Data/Articles/Case_1.txt."
        2. Same as above for this part of line 93: "Output/Case_5_Memo.txt" Currently, this is creating a memo for Case_5 in the Output folder. If you want an memo for Case 1 you would change it to "Output/Case_1_Memo.txt."
    4. In the terminal copy and paste this: 
        "cd /workspaces/ProgrammingForLawyers/Final_Project
python3 agent.py"
    5. Hit enter, and then check the Output folder.
    6. To check the accuracy of the memo, open the folder labeled answer_key.txt

SCORING THE OUTPUT:
    1. Open grader.py 
    2. Navigate to line 94, where the User will change the existing "Case_#" to correspond to whichever case number they want to score. 
    3. In the terminal, paste: "cd /workspaces/ProgrammingForLawyers/Final_Project
python3 grader.py"
    4. Hit enter, and check the Scores folder.

Note: There are five cases, I have cleared them all out so you can run them from scratch and have your own unique experience. 
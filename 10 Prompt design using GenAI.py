import pandas as pd

data = {
    "Prompt_ID": ["P101", "P102", "P103", "P104", "P105"],

    "Task": [
        "Explain photosynthesis",
        "Write a formal email",
        "Python debugging",
        "Summarize a report",
        "Compare algorithms"
    ],

    "Weak_Prompt": [
        "Explain photosynthesis",
        "Write an email",
        "Fix this code",
        "Summarize this",
        "Which algorithm is better?"
    ],

    "Improved_Prompt": [
        "Act as a science teacher. Explain photosynthesis "
        "to a student in under 100 words using an example.",

        "Act as a manager. Draft a formal email for a "
        "college student in under 100 words with a subject.",

        "Act as a Python expert. Review the code and "
        "explain three errors using bullet points.",

        "Act as an analyst. Summarize the project report "
        "in five bullet points.",

        "Act as a computer science expert. Compare "
        "linear search and binary search in a table."
    ]
}

df = pd.DataFrame(data)


def evaluate_prompt(prompt):
    text = prompt.lower()

    features = {
        "Role": any(
            word in text for word in
            ["act as", "you are"]
        ),

        "Context": any(
            word in text for word in
            ["student", "manager", "college", "project", "report"]
        ),

        "Clear task": any(
            word in text for word in
            ["explain", "draft", "review", "summarize", "compare"]
        ),

        "Constraints": any(
            word in text for word in
            ["words", "bullet", "under", "three", "five"]
        ),

        "Output format": any(
            word in text for word in
            ["table", "subject", "bullet points", "example"]
        )
    }

    return sum(features.values()), features


print("----- PROMPT DESIGN AND EVALUATION -----")

for _, row in df.iterrows():
    weak_score, _ = evaluate_prompt(row["Weak_Prompt"])

    improved_score, features = evaluate_prompt(
        row["Improved_Prompt"]
    )

    print(f"\nPrompt ID             : {row['Prompt_ID']}")
    print(f"Task                  : {row['Task']}")
    print(f"Weak prompt score     : {weak_score}/5")
    print(f"Improved prompt score : {improved_score}/5")

    print(
        "Satisfied features    :",
        ", ".join(k for k, v in features.items() if v)
    )

    print(
        "Evaluation            :",
        "Improved" if improved_score > weak_score
        else "Needs review"
    )

df["Weak_Score"] = df["Weak_Prompt"].apply(
    lambda x: evaluate_prompt(x)[0]
)

df["Improved_Score"] = df["Improved_Prompt"].apply(
    lambda x: evaluate_prompt(x)[0]
)

print("\n----- OVERALL SUMMARY -----")

print(
    "Average weak prompt score    :",
    round(df["Weak_Score"].mean(), 2)
)

print(
    "Average improved prompt score:",
    round(df["Improved_Score"].mean(), 2)
)

print("\nEvaluation completed. This is a rule-based "
      "prompt-quality checklist, not an LLM evaluation.")
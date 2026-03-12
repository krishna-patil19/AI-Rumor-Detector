import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def fact_check(claim, evidence):

    evidence_text = ""

    for e in evidence:
        evidence_text += f"{e['title']} : {e['content']}\n\n"

    prompt = f"""
You are an AI fact-checking assistant.

Claim:
{claim}

Evidence from news sources:
{evidence_text}

Instructions:
1 Determine if the claim is TRUE, FALSE, or UNCERTAIN.
2 Explain using the evidence.
3 If the rumor is FALSE, explain why the evidence contradicts it.
4 Give a credibility score from 0 to 100.

Return format:

Verdict:
Reason:
Credibility Score:
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}]
    )

    return response.choices[0].message.content
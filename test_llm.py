
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
)

def generate_maturity_explanation(final_grade):
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {
                "role": "system",
                "content": """
                You are an assistant explaining business maturity levels.

                The maturity scale ranges from Level 1 to Level 5.

                Level 1: Initial
                Level 2: Developing
                Level 3: Defined
                Level 4: Managed
                Level 5: Optimised

                Explain the meaning of the given maturity level
                in simple, professional language.

                Keep the response generic and concise.
                Do not invent information about the business.
                """
            },
            {
                "role": "user",
                "content": f"""
                The business has achieved maturity Level {final_grade}.

                Explain what this maturity level generally indicates.
                """
            }
        ],
        temperature=0.7
    )

    return(response.choices[0].message.content)

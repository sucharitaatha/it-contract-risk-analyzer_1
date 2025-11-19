from openai import OpenAI

class LLMClient:
    def __init__(self, api_key):
        self.client = OpenAI(api_key=api_key)

    def analyze_contract(self, contract_text):
        prompt = f'''
You are a contract analysis model. Extract the following:
1. Parties involved
2. Effective dates
3. Obligations of each party
4. Payment terms
5. Termination clauses
6. Liability clauses
7. Indemnification clauses
8. Fees
9. Risk score (Low/Medium/High)

Return JSON only.
Contract text:
{contract_text}
'''

        response = self.client.chat.completions.create(
            model="gpt-4.1",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1
        )

        return response.choices[0].message["content"]
# Prompts for IT Contract Risk Analysis

## Contract Analysis Prompt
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

## Risk Assessment Prompt
Analyze the following contract for predefined risk clauses and provide a risk assessment based on the identified clauses. Include a risk score and any recommendations for mitigation.

Contract text:
{contract_text}

## Chatbot Inquiry Prompt
You are a chatbot designed to answer questions about contracts. Respond to the user's inquiry based on the provided contract text.

User inquiry:
{user_inquiry}
Contract text:
{contract_text}
import logging
import os
from openai import OpenAI

logger = logging.getLogger(__name__)

class LLMAgent:
    def __init__(self, config_path: str):
        # Initialize OpenAI Client
        # Load API key from environment variable for security
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            logger.warning("OPENAI_API_KEY not found in environment variables.")
        
        self.client = OpenAI(api_key=api_key)

    def generate_report(self, transaction: dict, similar_cases: list) -> str:
        """
        Generates a fraud investigation report using RAG and OpenAI.
        """
        
        # 1. Construct the Context (The "R" in RAG)
        context_str = ""
        for i, case in enumerate(similar_cases):
            payload = case.get("payload", {})
            score = case.get("score", 0.0)
            context_str += f"- Case {i+1} (Similarity: {score:.2f}): Amount=${payload.get('Amount', 0)}, V1={payload.get('V1', 0):.2f}\n"

        # 2. Construct the Prompt
        prompt = f"""
        You are a Senior Fraud Analyst at a major bank.
        Analyze this suspicious transaction and provide a professional investigation report.
        
        SUSPICIOUS TRANSACTION:
        - Amount: ${transaction.get('Amount')}
        - Time: {transaction.get('Time')}
        - V1 (Principal Component): {transaction.get('V1')}
        
        SIMILAR HISTORICAL FRAUD CASES (Retrieved from Database):
        {context_str}
        
        INSTRUCTIONS:
        1.  **Structure**: Use Markdown headers and bullet points.
        2.  **Analysis**: Compare the current transaction to the historical cases.
        3.  **Verdict**: Explain WHY this is likely fraud (e.g., "Matches high-value anomaly pattern").
        4.  **Action**: Recommend specific actions (e.g., "Call customer", "Freeze card").
        5.  **Tone**: Professional, concise, and direct. Avoid run-on sentences.
        
        FORMAT EXAMPLE:
        ### 🚨 Risk Analysis
        *   **Observation**: Transaction amount ($X) is significantly higher than...
        *   **Pattern Match**: Similar to Case 1 where V14 was...
        
        ### 🛡️ Recommended Action
        *   **Immediate**: Freeze account...
        """
        
        try:
            # 3. Generate Response via OpenAI
            response = self.client.chat.completions.create(
                model="gpt-4o-mini", # Cost-effective model
                messages=[
                    {"role": "system", "content": "You are a helpful and precise fraud detection assistant."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=200,
                temperature=0.3
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"OpenAI API Error: {e}")
            return self._generate_fallback_report(transaction, similar_cases)

    def _generate_fallback_report(self, transaction: dict, similar_cases: list) -> str:
        """Generates a template-based report when LLM is unavailable."""
        return f"""
### ⚠️ Offline Analysis (Network Restricted)
*   **Status**: The AI Agent could not reach OpenAI (likely due to Snowflake network policies).
*   **Fallback Analysis**:
    *   **Transaction Amount**: ${transaction.get('Amount')}
    *   **Anomaly Score**: High (Detected by XGBoost)
    *   **Similar Cases Found**: {len(similar_cases)}

### 🛡️ Recommended Action
*   **Immediate**: Review transaction manually.
*   **Note**: To enable full AI analysis, configure Snowflake External Access Integration for `api.openai.com`.
"""

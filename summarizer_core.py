import boto3
import botocore.exceptions

def summarize(text):
    blocks = [{"text": text}]

    system_msg = [{
        "text": """
Summarize the text clearly in the following structure:

<4–6 sentence overview>

### Key Points
- 
- 
- 
- 

### Actionable Insights
- 
- 
- 

Do not add disclaimers or meta comments.
"""
    }]

    try:
        session = boto3.Session()
        client = session.client("bedrock-runtime", region_name="us-west-2")

        res = client.converse(
            modelId="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
            messages=[{"role": "user", "content": blocks}],
            system=system_msg,
            inferenceConfig={"maxTokens": 800, "temperature": 0}
        )

        return res["output"]["message"]["content"][0]["text"]

    except botocore.exceptions.NoCredentialsError:
        return "AWS credentials not configured. Run: aws configure"
    except Exception as e:
        return str(e)

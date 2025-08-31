from dotenv import load_dotenv
import requests
from typing import Optional
import json
import os

# Load secrets from .env
load_dotenv()

BASE_API_URL = "https://api.langflow.astra.datastax.com"
LANGFLOW_ID = "f6f4a628-5ca3-49b9-bd0e-270a6175cb0a"   # your workspace/project ID
APPLICATION_TOKEN = os.getenv("LANGFLOW_TOKEN")


def dict_to_string(obj, level=0):
    """Convert nested dict/list into a formatted string (like YouTuber did)."""
    strings = []
    indent = "  " * level

    if isinstance(obj, dict):
        for key, value in obj.items():
            if isinstance(value, (dict, list)):
                nested_string = dict_to_string(value, level + 1)
                strings.append(f"{indent}{key}: {nested_string}")
            else:
                strings.append(f"{indent}{key}: {value}")
    elif isinstance(obj, list):
        for idx, item in enumerate(obj):
            nested_string = dict_to_string(item, level + 1)
            strings.append(f"{indent}Item {idx + 1}: {nested_string}")
    else:
        strings.append(f"{indent}{obj}")

    return ", ".join(strings)


def ask_ai(profile, question):
    """Calls your Ask AI flow (dc233b71-13c3-4b39-b583-57a638c2ec26)."""
    flow_id = "dc233b71-13c3-4b39-b583-57a638c2ec26"
    api_url = f"{BASE_API_URL}/lf/{LANGFLOW_ID}/api/v1/run/{flow_id}"

    tweaks = {
        "TextInput-mkjLh": {
            "input_value": dict_to_string(profile)
        },
        # if you want to send question separately, add another TextInput node ID here
    }

    return run_flow(api_url, "", tweaks=tweaks)  # Empty message when using tweaks


def get_macros(profile, goals):
    """Calls your Macros flow (9f4b2f14-2691-4896-99bb-baabe64e5768)."""
    flow_id = "9f4b2f14-2691-4896-99bb-baabe64e5768"
    api_url = f"{BASE_API_URL}/lf/{LANGFLOW_ID}/api/v1/run/{flow_id}"

    # Handle None or empty values
    if not profile:
        raise ValueError("Profile data is required")
    
    if not goals:
        goals = ["Muscle Gain"]  # Default goal
    
    # Format goals properly
    goals_str = ", ".join(goals) if isinstance(goals, list) else str(goals)
    
    tweaks = {
        "TextInput-lGIdH": {
            "input_value": goals_str
        },
        "TextInput-Pf8ny": {
            "input_value": dict_to_string(profile)
        }
    }

    return run_flow(api_url, "", tweaks=tweaks)  # Empty message when using tweaks


def run_flow(api_url: str,
             message: str,
             output_type: str = "text",
             input_type: str = "text",
             tweaks: Optional[dict] = None,
             application_token: Optional[str] = APPLICATION_TOKEN) -> dict:
    """Generic runner for LangFlow API calls."""
    
    # Validate required parameters
    if not application_token:
        raise ValueError("LANGFLOW_TOKEN is required but not found in environment variables")
    
    payload = {
        "output_type": output_type,
        "input_type": input_type,
    }
    
    # Only include input_value if we're not using tweaks and message is not empty
    if tweaks:
        payload["tweaks"] = tweaks
    elif message:  # Only add input_value if message is not empty
        payload["input_value"] = message

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {application_token}"
    }

    try:
        response = requests.post(api_url, json=payload, headers=headers)
        
        # Print debug information for troubleshooting
        print(f"Request URL: {api_url}")
        print(f"Request payload: {json.dumps(payload, indent=2)}")
        print(f"Response status: {response.status_code}")
        print(f"Response headers: {dict(response.headers)}")
        
        if response.status_code != 200:
            print(f"Response content: {response.text}")
        
        response.raise_for_status()
        
        result = response.json()
        
        # Extract the actual result from the Langflow response structure
        if isinstance(result, dict):
            # Langflow typically returns results in a nested structure
            if "outputs" in result:
                outputs = result["outputs"]
                if outputs and len(outputs) > 0:
                    # Get the first output
                    first_output = outputs[0]
                    if "outputs" in first_output:
                        output_data = first_output["outputs"]
                        if output_data and len(output_data) > 0:
                            # Try to get the text content
                            text_output = output_data[0].get("results", {}).get("message", {}).get("text", "")
                            if text_output:
                                try:
                                    # Try to parse as JSON if it looks like JSON
                                    if text_output.strip().startswith('{') and text_output.strip().endswith('}'):
                                        return json.loads(text_output)
                                    else:
                                        return {"result": text_output}
                                except json.JSONDecodeError:
                                    return {"result": text_output}
        
        return result
        
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")
        print(f"Response content: {e.response.text if e.response else 'No response'}")
        raise
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise

PROMPT_PATTERNS = {
    "persona": {
        "template": "You are {role} with {experience}.\nYour style is {style}.\n\n{task}",
        "variables": ["role", "experience", "style", "task"],
        "temperature": 0.7,
    },
    "few_shot": {
        "template": "Here are examples:\n\n{examples}\n\nNow process this:\n{input}",
        "variables": ["examples", "input"],
        "temperature": 0.0,
    },
    "guardrail": {
        "template": "You are a {role}.\n\nRules:\n- ONLY answer about {domain}\n- If outside scope, say: 'I cannot help with that'\n- NEVER make up information\n\nUser: {question}",
        "variables": ["role", "domain", "question"],
        "temperature": 0.3,
    },
}

def build_prompt(pattern_name, variables):
    pattern = PROMPT_PATTERNS[pattern_name]
    rendered = pattern["template"].format(**variables)
    return {
        "system": f"You are an AI assistant using the {pattern_name} pattern.",
        "user": rendered,
        "temperature": pattern["temperature"],
    }
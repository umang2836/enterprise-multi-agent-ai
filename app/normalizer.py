import json
def normalize(input_type,content):
    if input_type=="json":
        try:return json.dumps(json.loads(content),indent=2,ensure_ascii=False)
        except json.JSONDecodeError:return content.strip()
    return content.strip()

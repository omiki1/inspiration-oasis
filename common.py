import json

def get_llm_response(client, *,
                     system_prompt='',
                     few_shot_prompt='',
                     user_prompt='',
                     model='deepseek-v4-pro',
                     temperature=0.8,
                     stream=False):
    messages = []

    if system_prompt:
        messages.append({'role': 'system', 'content': system_prompt})
    if few_shot_prompt:
        messages += json.loads(few_shot_prompt)
    if user_prompt:
        messages.append({'role': 'user', 'content': user_prompt})

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        stream=stream
    )

    if not stream:
        return resp.choices[0].message.content
    return resp

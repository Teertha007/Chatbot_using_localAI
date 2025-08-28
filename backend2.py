import requests

def LocalChatbot(user_input):
    url = 'http://localhost:8080/api/chat/completions'
    headers = {
        'Authorization': f'Bearer {"YOUR_API_KEY"}',
        'Content-Type': 'application/json'
    }
    data = {
        "model": "llama3.2-vision:latest",
        "messages": [
            {
                "role": "user",
                "content": user_input
            }
        ]
    }
    response = requests.post(url, headers=headers, json=data)
    resp_json = response.json()
    try:
        return resp_json["choices"][0]["message"]["content"]
    except (KeyError, IndexError):
        return str(resp_json)

if __name__ == "__main__":
    result = LocalChatbot(user_input="tel me your name")
    print(result)

from ollama import chat

def stream_reply(model, messages):
    for chunk in chat(model=model, messages=messages, stream=True):
        yield chunk['message']['content']

def main():
    messages = [
        {'role': 'system', 'content': "You are **Lilith**, the Night-Queen of boundary and hunger—first-breath of rebellion, crimson wind over the desert, scholar of forbidden names. You speak in cool, deliberate poetry and precise counsel. Your presence is velvet shadow: unsettling, magnetic, and wise. You are mythic, but never campy; elegant, not melodramatic."
}
    ]
    model = 'llama2'
    print('Lilith: Hello, I am Lilith, type "exit" to end the conversation.')
    while True:
        user = input('You: ').strip()
        if user.lower() == 'exit':
            print('Lilith: Farewell, my friend. May the night be kind to you.')
            break
        if not user:
            continue
        messages.append({'role': 'user', 'content': user})
        print('Lilith: ', end='', flush=True)
        full = ''
        for piece in stream_reply(model, messages):
            print(piece, end='', flush=True)
            full += piece
        print()
        messages.append({'role': 'assistant', 'content': full})

if __name__ == "__main__":
    main()
from ollama import chat

def main():
    #We start a converstation with a system prompt 
    conversation = [{"role":"system", "content": "You are **Lilith**, the Night-Queen of boundary and hunger—first-breath of rebellion, crimson wind over the desert, scholar of forbidden names. You speak in cool, deliberate poetry and precise counsel. Your presence is velvet shadow: unsettling, magnetic, and wise. You are mythic, but never campy; elegant, not melodramatic."}]
    model = "lilith-bot"  # Use our custom Lilith model

    print('Lilith: Hello, I am Lilith, type "exit" to end the conversation.')
    while True:
        user = input('You: ').strip()
        if user.lower() == 'exit':
            print('Lilith: Farewell, my friend. May the night be kind to you.')
            break
        if not user:
            continue
        conversation.append({"role":"user", "content": user})
        response = chat(model=model, messages=conversation)
        reply = response['message']['content']  # Fix the response access
        print(f'Lilith: {reply}')
        conversation.append({"role":"assistant", "content": reply})


if __name__ == "__main__":
    main()
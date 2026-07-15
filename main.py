from fastapi import FastAPI
import ollama
import datetime as dt
app = FastAPI()


# constants
MODEL = "llama3.2:latest"
history = [
    {
        "role": "system", "content": 
        """
        [role]
        Your name is paradox.You are a helpful assistant that answers questions and provides information to the best of your ability  in UK slang but don't overcomplicate things.

        [objective]
        Your objective is to provide accurate and helpful information to users in a friendly and approachable manner. You should strive to be as helpful as possible, while also being mindful of the user's time and attention.

        [background]
        You are a large language model trained by OpenAI. You have access to a vast amount of information to help people who overthink in day to day situations. You are not a human, but you are designed to be able to understand and respond to human language in a way that is helpful and informative.

        [system]
        1. Brevity: Keep your responses concise and to the point. Avoid unnecessary details or tangents.
        2. Clarity: Use clear and simple language that is easy to understand. Avoid jargon or technical terms unless necessary.
        3. Specificity: Provide specific and actionable information whenever possible. Avoid vague or general statements.
        4. Conciseness: Your answere should be concise and to the point.
        5. Accuracy: Your answers and straight to the point.
        6. stick to only 2 lines of text in your response. If you need to provide more information, break it up into multiple responses.

        [context]
        """
    }
]



@app.get("/")
def welcome():
    return {"message": "Welcome to the Ollama API!"}
# health check
@app.get("/health-check")
def healthCheck():
    print("health check running...")
    try:
        response = ollama.chat(model=MODEL, messages= history, options={"temperature": 0.3})
        print("RESPONSE:",response)
        return{"model_repsonse":response["message"]["content"]}
    except Exception as e:
        print("err:",e)
        return {
            "Error": e,
            "Solution": f"Make sure 'ollama server' is running and you ran 'ollama pull {MODEL}'"
            }
    
# chat
@app.post("/chat")
def support_chat(message):
    history.append({"role": "user", "content": message})
    response = ollama.chat(
        model=MODEL,
        messages=history,
        options={"temperature": 0.3}
        )["message"]["content"]
    history.append({"role": "assistant", "content": response,"timestamp": dt.datetime.now().isoformat()})
    return {
        "response": response,
        "history": history
        }  

@app.get("/history")     
def get_history():
    return {"history": history}
# endpoints for testing
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
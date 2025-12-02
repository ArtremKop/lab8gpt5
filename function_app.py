import logging
import azure.functions as func
from openai import OpenAI

app = func.FunctionApp()

@app.route(route="Gpt5Facade", auth_level=func.AuthLevel.FUNCTION)
def Gpt5Facade(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Gpt5Facade triggered")

    question = req.params.get("question") or req.params.get("prompt")
    if not question:
        try:
            body = req.get_json()
            question = body.get("question") or body.get("prompt") or body.get("text")
        except:
            pass
    
    if not question:
        return func.HttpResponse(
            "Please provide 'question' or 'prompt' parameter",
            status_code=400
        )

    client = OpenAI(
        api_key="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"
    )

    try:
        completion = client.chat.completions.create(
            model="gpt-5-nano",
            messages=[{"role": "user", "content": question}]
           
        )
        answer = completion.choices[0].message.content.strip()
        return func.HttpResponse(answer, mimetype="text/plain", status_code=200)

    except Exception as e:
        logging.error(f"OpenAI error: {str(e)}")
        return func.HttpResponse(f"Error: {str(e)}", status_code=500)
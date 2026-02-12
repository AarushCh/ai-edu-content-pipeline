def get_openrouter_response(prompt, api_key):
    try:
        # Configure the client for OpenRouter
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )
        
        # USE A RELIABLE MODEL ID
        # "google/gemini-2.0-flash-lite-preview-02-05:free" often changes. 
        # "google/gemini-pro:free" or "meta-llama/llama-3-8b-instruct:free" are safer bets.
        response = client.chat.completions.create(
            model="google/gemini-pro:free", 
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        # Clean up the response text
        text = response.choices[0].message.content
        
        # Find the JSON part (sometimes models add text before/after)
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0]
        elif "```" in text:
             text = text.split("```")[1].split("```")[0]
             
        return json.loads(text.strip())
        
    except Exception as e:
        return {"error": str(e)}
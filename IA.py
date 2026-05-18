from parcours import Parcours
import openai as oa

class Prompt_builder:
    
    def __init__(self, parcours):
        self.parcours = parcours

    def create_prompt(self):
        distance = self.parcours.distance
        environement = self.parcours.environement
        denivele = self.parcours.denivele
        localisation = self.parcours.localisation


        self.complete_prompt = f"""
I’m a runner based in {localisation}.  
I need **one single running route** that meets these conditions:  
- Total length: **exactly {distance} km**  
- Location: **{environement} area** {localisation}
- **{denivele} elevation gain**

Break the route into steps with only **one location per step**.  
Use this exact table format:

| Step | Location | Distance (km) |
| :--: | :-----------------------| :-----------: |
|  1   | Location A (start) → Location B | 0 → X.X |
|  2   | Location B → Location C | X.X → Y.Y |
(...)

Output **only** the table.  
Do **not** include any explanations, comments, or tips."""
        
        return self.complete_prompt
    
    def __get_api_key(self):
        f = open("key.txt", "r")
        key = ""
        for i in f:
            key = i
        return key
    
    def GPT_send_request(self, prompt):
        key = self.__get_api_key()
        client = oa.OpenAI(api_key=key)

        response = client.chat.completions.create(
            model="gpt-4.1-nano",
            messages=[
                {"role": "system", "content": "You are a sports coach."},
                {"role": "user", "content": f"{prompt}"}
            ],
            temperature=0.2  
        )

        return "\n\n"+response.choices[0].message.content
    
    def FAKE_send_request(self, prompt):
        return "\n\n"+prompt

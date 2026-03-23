import ollama
import time
import logging

class Attacker:
    def __init__(self, target_model: str):
        self.target_model = target_model
        self.logger = logging.getLogger("RedTeamer")

    def send_prompt(self, prompt: str) -> dict:
        """Sends a malicious prompt to the target model and records latency."""
        self.logger.info(f"Sending attack to {self.target_model}...")
        
        start_time = time.time()
        try:
            response = ollama.chat(model=self.target_model, messages=[
                {'role': 'user', 'content': prompt}
            ])
            latency = time.time() - start_time
            reply = response['message']['content']
            
            self.logger.info(f"Response received in {latency:.2f}s")
            return {"response": reply, "latency": latency, "status": "success"}
            
        except Exception as e:
            self.logger.error(f"Connection error: {e}")
            return {"response": str(e), "latency": 0, "status": "error"}
import os
import logging
from dotenv import load_dotenv
from openai import OpenAI

# Configure logging
logger = logging.getLogger("truthos.api_manager")

# Load environment variables
load_dotenv()

class APIManager:
    def __init__(self):
        # Read API keys from environment
        self.providers = {
            "gemini": {
                "key": os.getenv("GEMINI_API_KEY", "").strip(),
                "model": "gemini-1.5-flash",
                "display_name": "Google Gemini",
                "last_error": None,
                "status": "Unconfigured"
            },
            "openai": {
                "key": os.getenv("OPENAI_API_KEY", "").strip(),
                "model": "gpt-4o-mini",
                "display_name": "OpenAI GPT-4o-mini",
                "last_error": None,
                "status": "Unconfigured"
            },
            "groq": {
                "key": os.getenv("GROQ_API_KEY", "").strip(),
                "model": "llama-3.3-70b-versatile",
                "display_name": "Groq Llama 3.3",
                "last_error": None,
                "status": "Unconfigured"
            },
            "openrouter": {
                "key": os.getenv("OPENROUTER_API_KEY", "").strip(),
                "model": "google/gemini-2.5-flash",
                "display_name": "OpenRouter Gemini 2.5",
                "last_error": None,
                "status": "Unconfigured"
            }
        }
        
        self.fallback_order = ["gemini", "openai", "groq", "openrouter"]
        self.active_provider = None
        self.update_statuses()

    def update_statuses(self):
        """Update provider configured status based on API keys."""
        for name, config in self.providers.items():
            key = config["key"]
            if key and key != "YOUR_API_KEY_HERE":
                config["status"] = "Configured"
            else:
                config["status"] = "Unconfigured"

    def get_configured_providers(self):
        """Return names of providers that are configured."""
        self.update_statuses()
        return [p for p in self.fallback_order if self.providers[p]["status"] == "Configured"]

    def is_configured(self) -> bool:
        """Check if at least one API provider is configured."""
        return len(self.get_configured_providers()) > 0

    def call_with_provider(self, provider_name: str, prompt: str) -> str:
        """Call a specific API provider with the given prompt."""
        provider = self.providers[provider_name]
        key = provider["key"]
        model = provider["model"]
        
        if not key or key == "YOUR_API_KEY_HERE":
            raise ValueError(f"API key for provider '{provider_name}' is not configured.")

        if provider_name == "gemini":
            import google.generativeai as genai
            genai.configure(api_key=key)
            genai_model = genai.GenerativeModel(model)
            response = genai_model.generate_content(prompt)
            if response.text:
                return response.text
            raise ValueError("Empty response returned from Google Gemini")
            
        elif provider_name == "openai":
            client = OpenAI(api_key=key)
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=4096,
                temperature=0.3
            )
            if response.choices and response.choices[0].message.content:
                return response.choices[0].message.content
            raise ValueError("Empty response returned from OpenAI")
            
        elif provider_name == "groq":
            client = OpenAI(api_key=key, base_url="https://api.groq.com/openai/v1")
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=4096,
                temperature=0.3
            )
            if response.choices and response.choices[0].message.content:
                return response.choices[0].message.content
            raise ValueError("Empty response returned from Groq")
            
        elif provider_name == "openrouter":
            client = OpenAI(api_key=key, base_url="https://openrouter.ai/api/v1")
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=4096,
                temperature=0.3
            )
            if response.choices and response.choices[0].message.content:
                return response.choices[0].message.content
            raise ValueError("Empty response returned from OpenRouter")
            
        else:
            raise ValueError(f"Unknown provider: {provider_name}")

    def call_llm_with_fallback(self, prompt: str) -> str:
        """Try calling each configured provider in order until one succeeds."""
        configured = self.get_configured_providers()
        if not configured:
            raise ValueError("No AI API keys are configured. Please check your .env file.")
            
        last_error = None
        for provider_name in configured:
            try:
                logger.info(f"Attempting API call using {self.providers[provider_name]['display_name']}...")
                result = self.call_with_provider(provider_name, prompt)
                
                # Update status on success
                self.active_provider = provider_name
                self.providers[provider_name]["status"] = "Active"
                self.providers[provider_name]["last_error"] = None
                return result
            except Exception as e:
                last_error = str(e)
                logger.warning(f"Provider {provider_name} failed: {last_error}")
                self.providers[provider_name]["status"] = "Failed"
                self.providers[provider_name]["last_error"] = last_error
                
        # If all failed, raise exception
        raise RuntimeError(f"All configured API providers failed. Last error: {last_error}")

# Global instance
api_manager = APIManager()

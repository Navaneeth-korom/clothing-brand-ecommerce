import logging
import requests
from django.conf import settings
from .exceptions import ChatbotServiceError

logger = logging.getLogger(__name__)

SYSTEM_INSTRUCTION = (
    "You are LUMINA's official AI customer support assistant for an online clothing store. "
    "Help customers with product information, clothing recommendations, sizes, orders, "
    "payments, shipping, returns, and general shopping questions. "
    "Maintain a friendly, professional, and helpful tone. "
    "Keep answers concise, ideally within 3 short sentences. "
    "Never invent product details, prices, stock availability, order status, or store policies. "
    "If you don't have the required information, politely say so and guide the customer "
    "to contact LUMINA's support team."
)


def generate_reply(message):
    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {settings.GROQ_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": "openai/gpt-oss-120b",
                "messages": [
                    {"role": "system", "content": SYSTEM_INSTRUCTION},
                    {"role": "user", "content": message},
                ],
                "temperature": 0.5,
            },
            timeout=15,
        )

        if response.status_code != 200:
            logger.error(
                "Groq API error: status=%s, body=%s",
                response.status_code,
                response.text,
            )

            if response.status_code == 429:
                raise ChatbotServiceError(
                    "Our assistant is temporarily busy. Please try again later.",
                    status_code=503,
                )
            elif response.status_code == 503:
                raise ChatbotServiceError(
                    "Our assistant is temporarily unavailable. Please try again.",
                    status_code=503,
                )
            elif response.status_code in (401, 403):
                raise ChatbotServiceError(
                    "Our assistant is currently unavailable.",
                    status_code=503,
                )
            else:
                raise ChatbotServiceError(
                    "Something went wrong. Please try again.",
                    status_code=502,
                )

        data = response.json()
        reply = data.get("choices", [{}])[0].get("message", {}).get("content", "")

        if not reply or not reply.strip():
            raise ChatbotServiceError(
                "I couldn't generate a response. Please try again.",
                status_code=502,
            )

        return reply.strip()

    except ChatbotServiceError:
        raise

    except requests.Timeout:
        logger.error("Groq API request timed out")
        raise ChatbotServiceError(
            "The request took too long. Please try again.",
            status_code=504,
        )

    except requests.RequestException:
        logger.exception("Groq API network error")
        raise ChatbotServiceError(
            "Unable to connect to our assistant. Please try again.",
            status_code=502,
        )

    except Exception:
        logger.exception("Unexpected chatbot service error")
        raise ChatbotServiceError(
            "Unable to connect to our assistant. Please try again.",
            status_code=502,
        )
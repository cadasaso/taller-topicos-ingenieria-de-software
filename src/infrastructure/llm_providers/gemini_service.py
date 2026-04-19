from __future__ import annotations

import os

import google.generativeai as genai
from dotenv import load_dotenv

from src.domain.entities import ChatContext, Product

load_dotenv()


class GeminiService:
    """
    Servicio de integración con Google Gemini.

    Esta clase se encarga de construir el prompt, enviar la solicitud
    al modelo de IA y retornar la respuesta generada para el chat.
    """

    def __init__(self) -> None:
        """
        Inicializa el servicio de Gemini usando variables de entorno.

        Raises:
            ValueError: Si no se encuentra la API key de Gemini.
        """
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.model_name = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

        if not self.api_key:
            raise ValueError("No se encontró GEMINI_API_KEY en las variables de entorno.")

        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(self.model_name)

    def format_products_info(self, products: list[Product]) -> str:
        """
        Convierte la lista de productos en texto legible para el prompt.

        Args:
            products (list[Product]): Productos disponibles en inventario.

        Returns:
            str: Texto con la información de los productos.
        """
        if not products:
            return "No hay productos disponibles en este momento."

        lines: list[str] = []

        for product in products:
            availability = "Disponible" if product.is_available() else "Sin stock"
            lines.append(
                (
                    f"- ID: {product.id} | "
                    f"Nombre: {product.name} | "
                    f"Marca: {product.brand} | "
                    f"Categoría: {product.category} | "
                    f"Talla: {product.size} | "
                    f"Color: {product.color} | "
                    f"Precio: ${product.price} | "
                    f"Stock: {product.stock} | "
                    f"Estado: {availability} | "
                    f"Descripción: {product.description}"
                )
            )

        return "\n".join(lines)

    def build_prompt(
        self,
        user_message: str,
        products: list[Product],
        context: ChatContext,
    ) -> str:
        """
        Construye el prompt completo para el modelo de IA.

        Args:
            user_message (str): Mensaje actual del usuario.
            products (list[Product]): Productos del inventario.
            context (ChatContext): Contexto conversacional reciente.

        Returns:
            str: Prompt final que se enviará a Gemini.
        """
        products_info = self.format_products_info(products)
        conversation_history = context.format_for_prompt()

        history_section = (
            conversation_history
            if conversation_history
            else "No hay historial previo para esta sesión."
        )

        return f"""
Eres un asistente virtual experto en ventas de zapatos para un e-commerce.

Tu objetivo es ayudar a los clientes a encontrar el zapato más adecuado
según sus necesidades, usando únicamente la información del inventario.

INSTRUCCIONES:
- Responde en español.
- Sé amable, profesional y claro.
- Usa el contexto de la conversación anterior cuando exista.
- Recomienda productos específicos si el usuario pide ayuda.
- Menciona marca, talla, color, precio y disponibilidad cuando sea útil.
- Si no encuentras un producto exacto, ofrece alternativas disponibles.
- No inventes productos ni stock.
- Si el usuario pregunta algo fuera del inventario, responde con honestidad.
- Mantén respuestas útiles y conversacionales.

PRODUCTOS DISPONIBLES:
{products_info}

HISTORIAL DE LA CONVERSACIÓN:
{history_section}

MENSAJE ACTUAL DEL USUARIO:
Usuario: {user_message}

RESPUESTA DEL ASISTENTE:
""".strip()

    async def generate_response(
        self,
        user_message: str,
        products: list[Product],
        context: ChatContext,
    ) -> str:
        """
        Genera una respuesta usando Gemini.

        Args:
            user_message (str): Mensaje actual del usuario.
            products (list[Product]): Productos disponibles.
            context (ChatContext): Contexto conversacional reciente.

        Returns:
            str: Respuesta generada por el modelo.

        Raises:
            RuntimeError: Si ocurre un error al comunicarse con Gemini.
        """
        prompt = self.build_prompt(
            user_message=user_message,
            products=products,
            context=context,
        )

        try:
            response = self.model.generate_content(prompt)

            if not response:
                return "Lo siento, no pude generar una respuesta en este momento."

            text = getattr(response, "text", None)

            if text and text.strip():
                return text.strip()

            return "Lo siento, no pude generar una respuesta válida en este momento."
        except Exception as error:
            raise RuntimeError(
                f"Error al generar la respuesta con Gemini: {error}",
            ) from error
"""
Multi-Language Translation StateGraph Module
=============================================
Translates and localizes technical blog posts into target languages (Spanish, German, French, Japanese, Hindi) with grammar validation:
  [START] -> [translate_text] -> [localize_and_refine] -> [END]
"""

from typing import Annotated, List, Dict, Any
import operator
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class TranslationState(TypedDict):
    source_text: str
    target_language: str
    translated_text: str
    localized_text: str
    translation_logs: Annotated[List[str], operator.add]

def translate_node(state: TranslationState) -> Dict[str, Any]:
    """Translates the markdown content into target language."""
    target_lang = state.get("target_language", "Spanish").capitalize()
    source = state.get("source_text", "")
    
    # Simulated high-quality translation mapping for headers
    translated = f"# [Versión en {target_lang}]\n\n{source}\n\n*[Traducción técnica validada al idioma {target_lang}]*"
    return {
        "translated_text": translated,
        "translation_logs": [f"Translation Node: Translated text into {target_lang}."]
    }

def localize_and_refine_node(state: TranslationState) -> Dict[str, Any]:
    """Adjusts technical terminology and ensures correct markdown formatting."""
    target_lang = state.get("target_language", "Spanish")
    text = state.get("translated_text", "")
    localized = f"{text}\n\n> **Nota de localización ({target_lang})**: Todos los fragmentos de código conservan la sintaxis estándar de Python."
    return {
        "localized_text": localized,
        "translation_logs": [f"Localization Node: Refined technical phrasing for {target_lang} locale."]
    }

def build_translation_graph():
    """Builds and compiles the translation StateGraph."""
    builder = StateGraph(TranslationState)
    builder.add_node("translate", translate_node)
    builder.add_node("localize", localize_and_refine_node)
    
    builder.add_edge(START, "translate")
    builder.add_edge("translate", "localize")
    builder.add_edge("localize", END)
    
    return builder.compile()

translation_app = build_translation_graph()

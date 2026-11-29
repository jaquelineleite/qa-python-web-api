"""Small, deterministic example used to demonstrate conversational QA.

The audio recognizer is injected by the caller. This module does not perform
speech recognition and does not connect to an external AI or banking service.
"""
from __future__ import annotations

from io import BytesIO
import unicodedata
import wave
from collections.abc import Callable


SALDO_RESPONSE = "Seu saldo demonstrativo é R$ 1.250,00."
EXTRATO_RESPONSE = "Aqui está o extrato demonstrativo."
FALLBACK_RESPONSE = "Não entendi. Você pode reformular a pergunta?"


def normalize_text(text: str) -> str:
    """Normalize Portuguese text for deterministic intent matching."""
    normalized = unicodedata.normalize("NFD", text.casefold())
    without_accents = "".join(
        character for character in normalized
        if unicodedata.category(character) != "Mn"
    )
    return " ".join(
        "".join(character if character.isalnum() else " " for character in without_accents).split()
    )


def answer_from_text(text: str) -> str:
    """Return a fixed demonstration response for supported text intents."""
    normalized = normalize_text(text)
    if normalized in {
        "saldo",
        "qual meu saldo",
        "qual e meu saldo",
        "me fala meu saldo",
        "quanto tenho na conta",
    }:
        return SALDO_RESPONSE
    if normalized in {
        "extrato",
        "ver extrato",
        "quero ver meu extrato",
        "quero consultar o extrato",
    }:
        return EXTRATO_RESPONSE
    return FALLBACK_RESPONSE


def answer_from_audio(
    audio: bytes,
    transcriber: Callable[[bytes], str],
) -> str:
    """Validate a WAV payload, pass it to an injected recognizer, and answer.

    The recognizer is supplied externally so tests can be deterministic. This
    function validates audio handling and the handoff to text processing; it
    does not assess acoustic recognition quality.
    """
    if not audio:
        raise ValueError("O áudio está vazio.")

    try:
        with wave.open(BytesIO(audio), "rb") as wav_file:
            if wav_file.getnframes() == 0:
                raise ValueError("O áudio não contém quadros.")
            if wav_file.getframerate() <= 0:
                raise ValueError("A taxa de amostragem do áudio é inválida.")
    except (wave.Error, EOFError) as error:
        raise ValueError("O arquivo enviado não é um WAV válido.") from error

    transcript = transcriber(audio)
    if not isinstance(transcript, str):
        raise TypeError("A transcrição precisa ser um texto.")
    if not transcript.strip():
        return FALLBACK_RESPONSE
    return answer_from_text(transcript)

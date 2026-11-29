"""Tests for the deterministic conversational input demonstration."""
from __future__ import annotations

from io import BytesIO
import wave

import pytest

from examples.conversational_assistant import (
    EXTRATO_RESPONSE,
    FALLBACK_RESPONSE,
    SALDO_RESPONSE,
    answer_from_audio,
    answer_from_text,
)


class StubTranscriber:
    """Deterministic stand-in; it does not recognize speech from the audio."""

    def __init__(self, transcript: str) -> None:
        self.transcript = transcript
        self.received_audio: list[bytes] = []

    def __call__(self, audio: bytes) -> str:
        self.received_audio.append(audio)
        return self.transcript


def make_wav_payload() -> bytes:
    """Build a tiny synthetic WAV payload; it is not a spoken recording."""
    buffer = BytesIO()
    with wave.open(buffer, "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(16_000)
        wav_file.writeframes(b"\x01\x00" * 160)
    return buffer.getvalue()


@pytest.mark.parametrize(
    "message",
    [
        "Qual meu saldo?",
        "QUAL É MEU SALDO!",
        "quanto tenho na conta",
        "me fala meu saldo",
    ],
)
def test_text_variations_return_demo_balance(message: str) -> None:
    assert answer_from_text(message) == SALDO_RESPONSE


@pytest.mark.parametrize(
    "message",
    ["Quero ver meu extrato.", "VER EXTRATO", "quero consultar o extrato"],
)
def test_text_variations_return_demo_statement(message: str) -> None:
    assert answer_from_text(message) == EXTRATO_RESPONSE


def test_unrecognized_text_returns_fallback() -> None:
    assert answer_from_text("Pode me ajudar com outra coisa?") == FALLBACK_RESPONSE


def test_valid_wav_is_passed_to_transcriber_and_transcript_is_answered() -> None:
    audio = make_wav_payload()
    transcriber = StubTranscriber("Qual meu saldo?")

    result = answer_from_audio(audio, transcriber)

    assert result == SALDO_RESPONSE
    assert transcriber.received_audio == [audio]


def test_empty_transcript_returns_fallback() -> None:
    result = answer_from_audio(make_wav_payload(), StubTranscriber("   "))

    assert result == FALLBACK_RESPONSE


@pytest.mark.parametrize("audio", [b"", b"not a wav file"])
def test_empty_or_invalid_audio_is_rejected(audio: bytes) -> None:
    transcriber = StubTranscriber("Qual meu saldo?")

    with pytest.raises(ValueError):
        answer_from_audio(audio, transcriber)

    assert transcriber.received_audio == []

"""Formatting and token accounting for the pipeline."""
import json
import os
from typing import Any, Dict, List

try:
    import tiktoken
except ImportError:
    tiktoken = None


def _get_token_encoder():
    if tiktoken is None:
        return None
    try:
        return tiktoken.get_encoding("cl100k_base")
    except Exception:
        try:
            return tiktoken.encoding_for_model("gpt-4o")
        except Exception:
            return None


TOKEN_ENCODER = _get_token_encoder()


def estimate_text_tokens(text: str) -> int:
    if not text:
        return 0
    if TOKEN_ENCODER is not None:
        try:
            return len(TOKEN_ENCODER.encode(text))
        except Exception:
            pass
    return max(1, int(len(text.encode("utf-8")) / 4))


def estimate_messages_tokens(messages: List[Dict[str, str]]) -> int:
    total = 0
    for message in messages:
        total += 4
        total += estimate_text_tokens(message.get("role", ""))
        content = message.get("content", "")
        if isinstance(content, str):
            total += estimate_text_tokens(content)
        else:
            total += estimate_text_tokens(json.dumps(content, ensure_ascii=False))
    return total + 2


def normalize_token_usage(messages: List[Dict[str, str]], response: str, token_usage) -> Dict[str, Any]:
    estimated_prompt = estimate_messages_tokens(messages)
    estimated_completion = estimate_text_tokens(response)

    provider_prompt = getattr(token_usage, "prompt_tokens", None) if token_usage else None
    provider_completion = getattr(token_usage, "completion_tokens", None) if token_usage else None
    provider_total = getattr(token_usage, "total_tokens", None) if token_usage else None

    prompt_suspicious = provider_prompt is None or provider_prompt < max(20, int(estimated_prompt * 0.25))
    completion_suspicious = provider_completion is None or provider_completion < max(10, int(estimated_completion * 0.25))

    final_prompt = estimated_prompt if prompt_suspicious else provider_prompt
    final_completion = estimated_completion if completion_suspicious else provider_completion
    final_total = final_prompt + final_completion

    return {
        "prompt_tokens": final_prompt,
        "completion_tokens": final_completion,
        "total_tokens": final_total,
        "provider_prompt_tokens": provider_prompt,
        "provider_completion_tokens": provider_completion,
        "provider_total_tokens": provider_total,
        "estimated_prompt_tokens": estimated_prompt,
        "estimated_completion_tokens": estimated_completion,
        "used_estimated_prompt": prompt_suspicious,
        "used_estimated_completion": completion_suspicious,
    }


def format_file_link(file_path):
    """Format a local file path as a file URI."""
    if not file_path:
        return ""
    abs_path = os.path.abspath(file_path).replace("\\", "/")
    if abs_path.startswith("/"):
        return f"file://{abs_path}"
    return f"file:///{abs_path}"

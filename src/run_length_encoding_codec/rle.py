"""Run-length encoding (RLE) - compressing a string by replacing
each maximal run of consecutive identical characters with the
character followed by its run length - built from scratch, along
with the matching decoder."""

from __future__ import annotations

__all__ = ["encode", "decode", "RunLengthEncodingError"]


class RunLengthEncodingError(ValueError):
    """Raised when decoding malformed run-length-encoded input."""


def encode(text: str) -> str:
    """Encodes `text` by replacing each maximal run of consecutive
    identical characters with the character followed by its count
    as a decimal number, e.g. `"aaabcc"` becomes `"a3b1c2"`.

    Every run's count is written even when it is `1`, rather than
    omitting it for single occurrences - this keeps encoding and
    decoding symmetric and unambiguous without needing any special
    case for "no number means one occurrence", at the cost of
    sometimes producing output slightly longer than the input for
    text with few or no repeated characters.
    """
    if not text:
        return ""

    encoded_parts = []
    current_character = text[0]
    run_length = 1

    for character in text[1:]:
        if character == current_character:
            run_length += 1
        else:
            encoded_parts.append(f"{current_character}{run_length}")
            current_character = character
            run_length = 1

    encoded_parts.append(f"{current_character}{run_length}")
    return "".join(encoded_parts)


def decode(encoded: str) -> str:
    """Decodes `encoded` (as produced by `encode`) back to the
    original text.

    Each character in the encoded string is immediately followed
    by one or more decimal digits giving its run length - the
    decoder reads one character, then greedily consumes every
    following digit character to form that run's count, before
    moving on to the next character/count pair. Raises
    `RunLengthEncodingError` if the input is malformed (a
    character with no following digits, or leftover input that
    does not fit this pattern).
    """
    if not encoded:
        return ""

    decoded_parts = []
    i = 0
    n = len(encoded)

    while i < n:
        character = encoded[i]
        i += 1

        digit_start = i
        while i < n and encoded[i].isdigit():
            i += 1

        if i == digit_start:
            raise RunLengthEncodingError(
                f"expected a run length after character {character!r} at position {digit_start}"
            )

        run_length = int(encoded[digit_start:i])
        decoded_parts.append(character * run_length)

    return "".join(decoded_parts)

"""Run-length encoding and decoding codec, built from scratch."""

from .rle import RunLengthEncodingError, decode, encode

__version__ = "0.1.0"

__all__ = ["encode", "decode", "RunLengthEncodingError"]

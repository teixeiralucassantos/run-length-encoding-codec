import random
import string

import pytest

from run_length_encoding_codec import RunLengthEncodingError, decode, encode


class TestEncode:
    def test_a_classic_example(self):
        assert encode("aaabcc") == "a3b1c2"

    def test_an_empty_string(self):
        assert encode("") == ""

    def test_a_single_character(self):
        assert encode("a") == "a1"

    def test_a_long_single_run(self):
        assert encode("aaaaaaaaaaaa") == "a12"

    def test_no_repeated_characters(self):
        assert encode("abc") == "a1b1c1"


class TestDecode:
    def test_a_classic_example(self):
        assert decode("a3b1c2") == "aaabcc"

    def test_an_empty_string(self):
        assert decode("") == ""

    def test_a_multi_digit_run_length(self):
        assert decode("a12") == "aaaaaaaaaaaa"

    def test_malformed_input_with_no_run_length_raises(self):
        with pytest.raises(RunLengthEncodingError):
            decode("a")

    def test_malformed_input_with_a_trailing_character_raises(self):
        with pytest.raises(RunLengthEncodingError):
            decode("a3b")


class TestRandomStressRoundTrip:
    def test_many_random_texts_round_trip_exactly(self):
        """The core correctness property: encoding then decoding
        any text must recover it exactly, across many random
        texts with varying alphabet sizes and run lengths
        (including texts with no repeated characters at all and
        texts that are a single long run)."""
        rng = random.Random(1)
        for _ in range(200):
            alphabet = rng.sample(string.ascii_lowercase, rng.randint(1, 5))
            length = rng.randint(0, 50)
            text = "".join(rng.choice(alphabet) for _ in range(length))
            assert decode(encode(text)) == text

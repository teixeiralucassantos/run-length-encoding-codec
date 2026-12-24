# run-length-encoding-codec

Run-length encoding (RLE) - compressing a string by replacing
each maximal run of consecutive identical characters with the
character followed by its run length - built entirely from
scratch, along with the matching decoder.

## Decisions worth knowing

- **Every run's count is written even when it is `1`**, rather
  than omitting it for single occurrences - this keeps encoding
  and decoding symmetric and unambiguous without any special case
  for "no number means one occurrence", at the cost of sometimes
  producing output slightly longer than the input for text with
  few or no repeated characters.
- **The decoder reads one character, then greedily consumes every
  following digit character** to form that run's count, before
  moving on to the next character/count pair - this correctly
  handles run lengths of any number of digits (`"a12"` decodes to
  twelve `a`s, not one `a` followed by the digit `1` and the digit
  `2`).
- **Malformed input (a character with no following digits, or
  input that runs out mid-pair) raises `RunLengthEncodingError`**
  rather than silently producing a wrong or partial result, since
  such input cannot have come from this encoder.

## Usage

```python
from run_length_encoding_codec import encode, decode

encode("aaabcc")       # "a3b1c2"
decode("a3b1c2")       # "aaabcc"
```

## Tests

`pytest` (11 tests) plus an end-to-end demo: a fax-scanline-
compression scenario demonstrating real size reduction on run-
heavy input, a no-repeated-characters case showing the encoding
can grow rather than shrink, malformed-input error cases, and 200
random texts with varying alphabet sizes matched for an exact
encode-then-decode round trip.

- `test_many_random_texts_round_trip_exactly` is the strongest
  available correctness check - confirming that decoding always
  recovers the exact original text, across many random texts
  including ones with no repeats at all and ones that are a single
  long run.

## Known limitations

- Only supports characters that are not themselves ASCII digits in
  the input text (since digits in the original text would be
  indistinguishable from run-length digits in the encoded output);
  this project's encoder does not guard against or escape that
  case.
- Produces output that can be *longer* than the input for text
  with few or no repeated runs, which is an inherent property of
  this simple encoding scheme, not a bug - RLE is only effective
  on data with long runs of repeated values.

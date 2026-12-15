# Crack 128 Big Numbers: Fastest Python Factorer

![competition](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)
![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/fouroneadoa/crack128-v1-1215/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/fouroneadoa/crack128-v1-1215/reward.svg)

Entry for [Crack 128 Big Numbers](https://make.fun/c/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) on make.fun.

`main.py` (Python 3.13, standard library only) factors up to 128 integers
below 2^62. Small factors under 1000 are extracted with one primorial gcd,
primality is decided by the deterministic 7-base Miller-Rabin test for
numbers below 2^64, perfect squares are split with `isqrt`, and remaining
composites go through a Pollard p-1 stage (B = 4000, via the C `pow`)
before a deterministic Pollard-Brent search with batched gcd. Repeated
inputs are cached, and every factor list is checked to multiply back to
its input before it is written.

## License

MIT, see [LICENSE](LICENSE).

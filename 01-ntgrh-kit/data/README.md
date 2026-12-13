# Data files of article 1 (NT-GRH kit)

All files are produced by scripts in `../code/` with fixed seeds, except the two
benchmark result files, which record one run on the author's laptop (see
`../paper/main.md`, Section 5, for hardware and software versions).

| File | Produced by | Content |
|---|---|---|
| `bach_bases_128.csv` | `bench/export_data.py` | The 1,836 primes a < 2 (128 ln 2)^2 = 15,743.48: every prime base Miller's test needs for n < 2^128 under Bach's bound. Columns `index,prime`. |
| `bach_bases_128_count.txt` | same | Count, bound and largest base (15,739). |
| `bases_by_bits.csv` | same | 2 (ln n)^2 and the number of prime bases for n = 2^bits - 1, bits = 32 ... 256. |
| `bounds_table.csv` | same (from `ntgrh.BOUNDS`) | Component, algorithm, bound, constant, hypothesis in the source's words, trust layer, source, verification mark ([V] primary read, [S] secondary). |
| `psi_values.csv` | same | psi_1 ... psi_13 (smallest strong pseudoprime to the first m prime bases), log2, digits, first prime witness, factorization. Values from the literature as recorded in memo 09; each is re-verified computationally by `tests/test_ntgrh.py`. |
| `worst_case_numbers.csv` | same | Certified worst cases (candidates) for `next_prime` at 2^32 ... 2^128, for `linnik_prime`/`ntt_prime` at q = 2^k, and the width of the Schoenfeld interval for `prime_count_bounds`. |
| `test_vectors_u128.csv` | same | 1,019 integers below 2^128 with expected primality (agreement of `ntgrh.is_prime_128` and `sympy.isprime` asserted at export). Read by `cpp/test_ntgrh.cpp`. |
| `bench_odd128.txt`, `bench_primes128.txt`, `bench_odd64.txt`, `bench_primes64.txt` | `bench/bench.py` | 1,000 random odd integers (top bit set) and 1,000 random primes at 128 and 64 bits. Shared by the Python and C++ benchmarks. |
| `bench_python.csv`, `bench_breakdown.csv` | `bench/bench.py` | Milliseconds per call for `ntgrh.is_prime_128`, `sympy.isprime` and the 7-base test extended naively; histogram of bases executed by path. |
| `bench_cpp.csv` | `cpp/bench_ntgrh.cpp` | Microseconds per call for `ntgrh::is_prime_u128` on the same inputs, with compiler string and whether `__int128` was available. |
| `seven_base_adversaries.txt` | `bench/find_7base_adversary.py` | Composites n = p(2p - 1) > 2^64 that are strong pseudoprimes to all seven bases of the 64-bit set (present only if the search found some within its time budget). |

Sources of the constants: see `bounds_table.csv` and the References of the paper.

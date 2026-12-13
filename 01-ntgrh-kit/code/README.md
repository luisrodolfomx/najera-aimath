# NT-GRH kit: code

Python 3 (standard library) reference implementation and a C++17 header generated
from it.  No installation; `sympy` and `mpmath` are used only by the tests and the
benchmark as independent oracles.

```
ntgrh.py                 the kit (is_prime_128, least_qnr, sqrt_mod, primitive_root,
                         ntt_prime, next_prime, prime_count_bounds, linnik_prime, BOUNDS)
tests/test_ntgrh.py      python tests/test_ntgrh.py
bench/bench.py           python bench/bench.py        -> ../data/bench_python.csv
bench/export_data.py     python bench/export_data.py  -> ../data/*.csv
bench/find_7base_adversary.py   search for composites > 2^64 fooling the 7-base set
cpp/gen_header.py        python cpp/gen_header.py     -> cpp/ntgrh.hpp (embeds the base list)
cpp/ntgrh.hpp            header: is_prime_u64, is_prime_u128, is_prime_u128_verbose
cpp/test_ntgrh.cpp       g++ -std=c++17 -O2 cpp/test_ntgrh.cpp -o test_ntgrh && ./test_ntgrh ../data/test_vectors_u128.csv
cpp/bench_ntgrh.cpp      g++ -std=c++17 -O2 cpp/bench_ntgrh.cpp -o bench_ntgrh && ./bench_ntgrh ../data
```

Run everything from this directory (`code/`).

Trust layers are declared at the top of `ntgrh.py` and `cpp/ntgrh.hpp`.  Every
function's docstring names the theorem, the constant and the hypothesis it relies
on.  Only layer A (RH and GRH for Dirichlet L-functions, certified Lean archive of
20 November 2026) is used for correctness.  Layers O and X are never used.

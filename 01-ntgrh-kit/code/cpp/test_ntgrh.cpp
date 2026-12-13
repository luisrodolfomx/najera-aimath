// Cross-check ntgrh.hpp against the vectors exported by Python (data/test_vectors_u128.csv).
// Build:  g++ -std=c++17 -O2 -Wall -Wextra cpp/test_ntgrh.cpp -o test_ntgrh
// Run:    ./test_ntgrh ../data/test_vectors_u128.csv
#include "ntgrh.hpp"
#include <fstream>
#include <iostream>
#include <string>
#include <map>

int main(int argc, char** argv) {
    const char* path = argc > 1 ? argv[1] : "../data/test_vectors_u128.csv";
    std::ifstream in(path);
    if (!in) { std::cerr << "cannot open " << path << "\n"; return 2; }
    std::string line;
    std::getline(in, line);                      // header
    int pass = 0, fail = 0, io_fail = 0;
    std::map<std::string, int> by_path;
    while (std::getline(in, line)) {
        if (line.empty()) continue;
        std::size_t c1 = line.find(',');
        std::size_t c2 = line.find(',', c1 + 1);
        std::string nstr = line.substr(0, c1);
        int expected = std::stoi(line.substr(c1 + 1, c2 - c1 - 1));
        std::string comment = line.substr(c2 + 1);
        ntgrh::u128 n = ntgrh::parse_u128(nstr);
        if (ntgrh::to_string(n) != nstr) { ++io_fail; std::cout << "I/O roundtrip failed: " << nstr << "\n"; }
        ntgrh::Verdict v = ntgrh::is_prime_u128_verbose(n);
        by_path[v.path]++;
        if ((int)v.prime == expected) ++pass;
        else { ++fail; std::cout << "MISMATCH n=" << nstr << " expected " << expected << " got " << v.prime
                                 << " (" << comment << ", path " << v.path << ", bases " << v.bases_executed << ")\n"; }
    }
    // psi values: composite, and the recorded number of bases before the witness
    ntgrh::Verdict v12 = ntgrh::is_prime_u128_verbose(ntgrh::PSI_12);
    ntgrh::Verdict v13 = ntgrh::is_prime_u128_verbose(ntgrh::PSI_13);
    bool psi_ok = !v12.prime && !v13.prime && v12.bases_executed == 13 && v13.bases_executed == 14
                  && std::string(v12.path) == "psi13" && std::string(v13.path) == "bach";
    // 2^127 - 1 is prime (Mersenne M127); 2^128 - 159 is the largest 128-bit prime
    ntgrh::u128 m127(~0ULL, 0x7fffffffffffffffULL);
    ntgrh::u128 big(~0ULL - 158, ~0ULL);
    ntgrh::Verdict vm = ntgrh::is_prime_u128_verbose(m127);
    ntgrh::Verdict vb = ntgrh::is_prime_u128_verbose(big);
    bool extra_ok = vm.prime && vb.prime && vb.bases_executed == (int)ntgrh::BACH_BASE_COUNT_128;
    std::cout << "vectors: pass=" << pass << " fail=" << fail << " io_fail=" << io_fail << "\n";
    for (auto& kv : by_path) std::cout << "  path " << kv.first << ": " << kv.second << "\n";
    std::cout << "psi_12/psi_13 check: " << (psi_ok ? "ok" : "FAIL") << " (bases " << v12.bases_executed << ", " << v13.bases_executed << ")\n";
    std::cout << "M127 and 2^128-159 prime: " << (extra_ok ? "ok" : "FAIL") << " (bases for 2^128-159: " << vb.bases_executed << ")\n";
#if defined(__SIZEOF_INT128__)
    std::cout << "arithmetic path: unsigned __int128\n";
#else
    std::cout << "arithmetic path: portable 32-bit split (no __int128 on this compiler)\n";
#endif
    std::cout << "compiler: " << __VERSION__ << " sizeof(void*)=" << sizeof(void*) << "\n";
    return (fail == 0 && io_fail == 0 && psi_ok && extra_ok) ? 0 : 1;
}

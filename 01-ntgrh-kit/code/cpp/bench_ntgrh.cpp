// Benchmark ntgrh.hpp on the same inputs as bench/bench.py.
// Build:  g++ -std=c++17 -O2 cpp/bench_ntgrh.cpp -o bench_ntgrh
// Run:    ./bench_ntgrh ../data        (writes ../data/bench_cpp.csv)
#include "ntgrh.hpp"
#include <chrono>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <vector>

static std::vector<ntgrh::u128> load(const std::string& path) {
    std::vector<ntgrh::u128> v;
    std::ifstream in(path);
    std::string s;
    while (std::getline(in, s)) if (!s.empty()) v.push_back(ntgrh::parse_u128(s));
    return v;
}

int main(int argc, char** argv) {
    std::string data = argc > 1 ? argv[1] : "../data";
    const char* sets[4] = {"odd128", "primes128", "odd64", "primes64"};
    std::ofstream out(data + "/bench_cpp.csv");
    out << "set,calls,mean_us_per_call,primes_found,repeats,compiler,int128\n";
    std::cout << "set         calls   mean us/call   primes\n";
    for (const char* name : sets) {
        std::vector<ntgrh::u128> xs = load(data + "/bench_" + name + ".txt");
        if (xs.empty()) { std::cerr << "missing bench_" << name << ".txt\n"; continue; }
        double best = 1e300;
        int primes = 0;
        const int repeats = 5;
        for (int r = 0; r < repeats; ++r) {
            primes = 0;
            auto t0 = std::chrono::steady_clock::now();
            for (const auto& x : xs) primes += ntgrh::is_prime_u128(x);
            auto t1 = std::chrono::steady_clock::now();
            double us = std::chrono::duration<double, std::micro>(t1 - t0).count() / xs.size();
            if (us < best) best = us;
        }
        std::map<std::string, std::map<int, int>> hist;
        for (const auto& x : xs) { auto v = ntgrh::is_prime_u128_verbose(x); hist[v.path][v.bases_executed]++; }
        std::cout << name << std::string(12 - std::string(name).size(), ' ') << xs.size() << "    " << best << "    " << primes << "\n";
        for (auto& p : hist) for (auto& kv : p.second)
            std::cout << "     " << p.first << " bases=" << kv.first << " : " << kv.second << "\n";
        out << name << "," << xs.size() << "," << best << "," << primes << "," << repeats << ",\"" << __VERSION__ << "\","
#if defined(__SIZEOF_INT128__)
            << "yes\n";
#else
            << "no\n";
#endif
    }
    std::cout << "compiler: " << __VERSION__ << " sizeof(void*)=" << sizeof(void*) << "\n";
    return 0;
}

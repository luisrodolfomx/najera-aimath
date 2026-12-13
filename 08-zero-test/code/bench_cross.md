# Cross benchmark (87 cases: 85 decidable, 2 undefined; subprocess limit 20 s)

## Summary

| engine | correct ZERO | correct NONZERO | wrong | undecided | timeout | total time (s) |
|---|---|---|---|---|---|---|
| RN procedure (verified) | 52/52 | 32/33 | 0 | 1 | 0 | 2.0 |
| sympy simplify==0 | 46/52 | 31/33 | 0 | 6 | 2 | 148.9 |
| sympy equals(0) | 48/52 | 31/33 | 0 | 3 | 3 | 166.2 |
| sympy nsimplify==0 | 50/52 | 0/33 | 8 | 27 | 0 | 102.6 |
| sympy.N 30 digits, abs(v)<1e-25 | 51/52 | 21/33 | 13 | 0 | 0 | 103.2 |
| FLINT tca | [not run: FLINT unavailable] | [not run: FLINT unavailable] | | | | |

Undefined inputs (U01, U02): RN answers UNDEFINED with a ZERO sub-certificate; sympy simplify==0: NONZERO, NONZERO; sympy equals(0): NONZERO, NONZERO; sympy nsimplify==0: other: zoo, other: zoo; sympy.N 30 digits, abs(v)<1e-25: other: zoo, other: zoo.

## Per case

| id | expected | RN (verified, digits, s) | simplify | equals | nsimplify | numeric | tca |
|---|---|---|---|---|---|---|---|
| Z01 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z02 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z03 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z04 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z05 | ZERO | ZERO (ok, 30, 0.07) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z06 | ZERO | ZERO (ok, 30, 0.00) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z07 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z08 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z09 | ZERO | ZERO (ok, 30, 0.05) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z10 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z11 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z12 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z13 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z14 | ZERO | ZERO (ok, 30, 0.15) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z15 | ZERO | ZERO (ok, 30, 0.03) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z16 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z17 | ZERO | ZERO (ok, 30, 0.15) | other: -1/2 - sqrt(3)*I/2 + (-1)**(1/3) | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z18 | ZERO | ZERO (ok, 30, 0.04) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z19 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z20 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z21 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z22 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z23 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z24 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z25 | ZERO | ZERO (ok, 30, 0.00) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z26 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z27 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| Z28 | ZERO | ZERO (ok, 30, 0.11) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| N01 | NONZERO | NONZERO (ok, 60, 0.01) | NONZERO | NONZERO | other: -262537412640768744 + exp(sqrt(163)*pi) | NONZERO | [not run: FLINT unavailable] |
| N02 | NONZERO | NONZERO (ok, 30, 0.01) | NONZERO | NONZERO | other: -24591257752 + exp(sqrt(58)*pi) | NONZERO | [not run: FLINT unavailable] |
| N03 | NONZERO | NONZERO (ok, 30, 0.01) | NONZERO | NONZERO | other: -147197952744 + exp(sqrt(67)*pi) | NONZERO | [not run: FLINT unavailable] |
| N04 | NONZERO | NONZERO (ok, 30, 0.00) | NONZERO | NONZERO | other: -20 - pi + exp(pi) | NONZERO | [not run: FLINT unavailable] |
| N05 | NONZERO | NONZERO (ok, 60, 0.01) | NONZERO | NONZERO | other: -log(8000000000000000000000000000001/100 | ZERO | [not run: FLINT unavailable] |
| N06 | NONZERO | NONZERO (ok, 60, 0.00) | NONZERO | NONZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| N07 | NONZERO | NONZERO (ok, 60, 0.03) | NONZERO | NONZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| N08 | NONZERO | NONZERO (ok, 60, 0.01) | NONZERO | NONZERO | other: -2 + 2*exp(1/100000000000000000000000000 | ZERO | [not run: FLINT unavailable] |
| N09 | NONZERO | NONZERO (ok, 120, 0.01) | NONZERO | NONZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| N10 | NONZERO | NONZERO (ok, 30, 0.00) | NONZERO | NONZERO | other: -22/7 + pi | NONZERO | [not run: FLINT unavailable] |
| N11 | NONZERO | NONZERO (ok, 60, 0.01) | NONZERO | NONZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| N12 | NONZERO | NONZERO (ok, 120, 0.01) | timeout>20s | timeout>20s | other: -1 + 1000000000000000000000000000000*log | ZERO | [not run: FLINT unavailable] |
| N13 | NONZERO | NONZERO (ok, 30, 0.00) | NONZERO | NONZERO | other: -2508952 + exp(sqrt(22)*pi) | NONZERO | [not run: FLINT unavailable] |
| N14 | NONZERO | NONZERO (ok, 60, 0.01) | NONZERO | NONZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| N15 | NONZERO | NONZERO (ok, 120, 0.01) | timeout>20s | timeout>20s | ZERO | ZERO | [not run: FLINT unavailable] |
| U01 | UNDEFINED | UNDEFINED (ok, 0, 0.00) | NONZERO | NONZERO | other: zoo | other: zoo | [not run: FLINT unavailable] |
| U02 | UNDEFINED | UNDEFINED (ok, 0, 0.01) | NONZERO | NONZERO | other: zoo | other: zoo | [not run: FLINT unavailable] |
| RZ01 | ZERO | ZERO (ok, 30, 0.03) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| RZ02 | ZERO | ZERO (ok, 30, 0.03) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| RZ03 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| RZ04 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| RZ05 | ZERO | ZERO (ok, 30, 0.28) | ZERO | ZERO | other: -exp(exp(5))*exp(exp(E + exp(3/2))) + ex | NONZERO | [not run: FLINT unavailable] |
| RZ06 | ZERO | ZERO (ok, 30, 0.06) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| RN01 | NONZERO | NONZERO (ok, 30, 0.01) | NONZERO | NONZERO | other: -14*exp(E)/5 - 14*exp(sqrt(6))/5 + 8*exp | NONZERO | [not run: FLINT unavailable] |
| RN02 | NONZERO | NONZERO (ok, 30, 0.02) | NONZERO | NONZERO | other: -(1 + log(3))*(9/8 + exp(3/2))*log(4) +  | NONZERO | [not run: FLINT unavailable] |
| RN03 | NONZERO | NONZERO (ok, 30, 0.01) | NONZERO | NONZERO | other: -2 + exp(55/21) + exp(3*sqrt(2)) | NONZERO | [not run: FLINT unavailable] |
| RN04 | NONZERO | NONZERO (ok, 30, 0.02) | NONZERO | NONZERO | other: -4*sqrt(3)/3 + log(9)**2/log(6) + 3*sqrt | NONZERO | [not run: FLINT unavailable] |
| RN05 | NONZERO | NONZERO (ok, 30, 0.01) | NONZERO | NONZERO | other: -2 - sqrt(2) + 2*sqrt(7)*(sqrt(2) + exp( | NONZERO | [not run: FLINT unavailable] |
| RN06 | NONZERO | NONZERO (ok, 30, 0.01) | NONZERO | NONZERO | other: -exp(-2/3)*log(2) + log(7*E/6) + log(2/3 | NONZERO | [not run: FLINT unavailable] |
| C01 | ZERO | ZERO (ok, 30, 0.07) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C02 | ZERO | ZERO (ok, 30, 0.05) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C03 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C04 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C05 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C06 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C07 | ZERO | ZERO (ok, 30, 0.05) | other: -1/2 - (-1)**(2/3)/2 + exp(I*pi/3)/2 | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C08 | ZERO | ZERO (ok, 30, 0.01) | other: exp(pi) + (-1)**(1 - I) | None | ZERO | ZERO | [not run: FLINT unavailable] |
| C09 | ZERO | ZERO (ok, 30, 0.01) | other: -exp(-pi/2) + I**I | None | ZERO | ZERO | [not run: FLINT unavailable] |
| C10 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C11 | ZERO | ZERO (ok, 30, 0.05) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C12 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C13 | ZERO | ZERO (ok, 30, 0.01) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C14 | ZERO | ZERO (ok, 30, 0.03) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C15 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C16 | ZERO | ZERO (ok, 30, 0.02) | ZERO | ZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C17 | ZERO | ZERO (ok, 30, 0.06) | other: -CRootOf(x**2 + x + 1, 1) + exp(2*I*pi/3 | timeout>20s | ZERO | ZERO | [not run: FLINT unavailable] |
| C18 | ZERO | ZERO (ok, 60, 0.03) | other: log(-3 - I*pi/10000000000000000000000000 | None | other: log(-3 - I*pi/10000000000000000000000000 | ZERO | [not run: FLINT unavailable] |
| C19 | NONZERO | NONZERO (ok, 30, 0.01) | NONZERO | NONZERO | other: -2143**(1/4)*22**(3/4)/22 + pi | NONZERO | [not run: FLINT unavailable] |
| C20 | NONZERO | NONZERO (ok, 30, 0.00) | NONZERO | NONZERO | other: -exp(6) + pi**4 + pi**5 | NONZERO | [not run: FLINT unavailable] |
| C21 | NONZERO | NONZERO (ok, 60, 0.01) | NONZERO | NONZERO | other: -pi + sqrt(163)*log(262537412640768744)/ | ZERO | [not run: FLINT unavailable] |
| C22 | NONZERO | NONZERO (ok, 60, 0.01) | NONZERO | NONZERO | other: -262537412640768744 + exp(sqrt(163)*pi) | NONZERO | [not run: FLINT unavailable] |
| C23 | NONZERO | NONZERO (ok, 30, 0.01) | NONZERO | NONZERO | other: 355/113 - pi | NONZERO | [not run: FLINT unavailable] |
| C24 | NONZERO | NONZERO (ok, 30, 0.00) | NONZERO | NONZERO | other: -2721/1001 + E | NONZERO | [not run: FLINT unavailable] |
| C25 | NONZERO | NONZERO (ok, 30, 0.01) | NONZERO | NONZERO | other: -2*2**(1/51)*3**(62/85)*5**(13/17)*7**(4 | NONZERO | [not run: FLINT unavailable] |
| C26 | NONZERO | NONZERO (ok, 30, 0.02) | NONZERO | NONZERO | ZERO | ZERO | [not run: FLINT unavailable] |
| C27 | NONZERO | NONZERO (ok, 30, 0.01) | NONZERO | NONZERO | other: -145913/125000 + CRootOf(x**5 - x - 1, 0 | NONZERO | [not run: FLINT unavailable] |
| C28 | NONZERO | NONZERO (ok, 30, 0.01) | NONZERO | NONZERO | other: -pi + sqrt(2) + sqrt(3) | NONZERO | [not run: FLINT unavailable] |
| C29 | NONZERO | NONZERO (ok, 30, 0.01) | NONZERO | NONZERO | other: -2*I*pi | NONZERO | [not run: FLINT unavailable] |
| C30 | NONZERO | UNDECIDED (NO, 240, 0.01) | NONZERO | NONZERO | ZERO | ZERO | [not run: FLINT unavailable] |

## Case descriptions

- Z01: exp(log 2 + log 3) - 6
- Z02: e^{i pi} + 1
- Z03: log(e^2) - 2
- Z04: 2^(1/2) * 2^(1/2) - 2  (roots as exp(log/2))
- Z05: exp(log sqrt2 + log sqrt3) - sqrt6
- Z06: log(-1)^2 + pi^2
- Z07: exp(i pi/2) - i
- Z08: log 2 + log 3 - log 6
- Z09: log(1+sqrt2) + log(sqrt2-1)
- Z10: e^{2 pi i} - 1
- Z11: log(e^{3 pi i}) - i pi   (branch)
- Z12: exp(log(4)/2) - 2   (reducible root)
- Z13: exp(3)^2 - exp(2)^3   (algebraic over generators)
- Z14: sqrt2 + sqrt3 - sqrt(5 + 2 sqrt6)   (Yap)
- Z15: log(-e) - 1 - i pi   (cut, transcendental argument)
- Z16: log(exp(e)) - e   (nested)
- Z17: exp(i pi/3) - (1 + i sqrt3)/2
- Z18: log(i) - i pi/2
- Z19: log(e + e^2) - 1 - log(1 + e)
- Z20: exp(log(-3)) + 3   (cut, algebraic argument)
- Z21: exp(exp(exp(0))) - exp(exp(1))   (depth 3)
- Z22: (1+i)^2 - 2i
- Z23: cbrt(2)^3 - 2   (cube root as exp(log/3))
- Z24: log(-e^2/(1+i)) - 2 + log(1+i) - i pi
- Z25: exp(1) exp(-1) - 1
- Z26: exp(3 log 2) - 8
- Z27: log(2) log(3) - log(3) log(2) + (e^{i pi} + 1) log(5)
- Z28: exp(log(-sqrt2)) + sqrt2
- N01: e^{pi sqrt163} - 744 - 640320^3   (~ -7.5e-13)
- N02: e^{pi sqrt58} - 24591257752   (~ -1.8e-7)
- N03: e^{pi sqrt67} - 147197952744   (~ -1.3e-7)
- N04: e^pi - pi - 20   (~ -9e-4)
- N05: 3 log 2 - log(8 + 1e-30)   (~ -1.3e-31)
- N06: exp(1e-20) - 1 - 1e-20   (~ 5e-41)
- N07: Graham's 18 square roots   (~ 1e-37)
- N08: exp(log 2 + 1e-30) - 2   (~ 2e-30)
- N09: sqrt2 - 62-digit rational   (~ 1e-63)
- N10: pi - 22/7
- N11: e^pi - 46-digit rational   (~ 1e-47)
- N12: 1e30 log(1 + 1e-30) - 1   (~ -5e-31)
- N13: e^{pi sqrt22} - 2508952   (~ -1.8e-3)
- N14: exp(e) - exp(e + 1e-40)   (~ -1.5e-39)
- N15: log3/log2 - 60-digit rational   (~ 1e-60)
- U01: 1 / (exp(1) - exp(1))
- U02: log(e^{i pi} + 1)
- RZ01: random zero: exp(a+b) - exp(a) exp(b)
- RZ02: random zero: log(ab) - log a - log b  (a,b>0)
- RZ03: random zero: exp(log a) - a
- RZ04: random zero: log(exp a) - a  (a real)
- RZ05: random zero: exp(a+b) - exp(a) exp(b)
- RZ06: random zero: log(ab) - log a - log b  (a,b>0)
- RN01: random nonzero: random tree a - b
- RN02: random nonzero: random tree a - b
- RN03: random nonzero: random tree a - b
- RN04: random nonzero: random tree a - b
- RN05: random nonzero: random tree a - b
- RN06: random nonzero: random tree a - b
- C01: sqrt(2+sqrt3) - (sqrt6+sqrt2)/2
- C02: cbrt(2+sqrt5) - cbrt(sqrt5-2) - 1   (Bombelli)
- C03: 2^(log3/log2) - 3
- C04: (2^sqrt2)^sqrt2 - 4
- C05: log(e^2 e^3) - 5   (Calcium T_UNKNOWN example)
- C06: exp(exp(log(log 2))) - 2
- C07: (e^{i pi/3} + e^{-i pi/3})/2 - 1/2   (cos pi/3)
- C08: e^pi - (-1)^(-i)   (Gelfond)
- C09: i^i - e^(-pi/2)
- C10: log(sqrt2) - log(2)/2
- C11: exp((log2 + 2e)/2) - sqrt2 e^e   (constraint over Q(sqrt2))
- C12: log(-pi) - log(pi) - i pi
- C13: phi^2 - phi - 1   (phi implicit root of x^2-x-1 in (1,2))
- C14: log(phi) + log(phi - 1)   (implicit root)
- C15: q^5 - q - 1, q implicit real root of x^5-x-1
- C16: exp(5 log q) - q - 1   (implicit root)
- C17: exp(2 i pi/3) - w, w implicit root of x^2+x+1 in upper half plane
- C18: log(a) - log(-a) + i pi, a = -3 - (log(-3) - log 3)/10^50   (cut probe)
- C19: pi - (2143/22)^(1/4)   (Ramanujan, ~1e-9)
- C20: pi^4 + pi^5 - e^6   (~ -1.8e-5)
- C21: log(640320^3 + 744)/sqrt163 - pi   (~ -2.2e-28)
- C22: e^{pi sqrt163} - 744 - 640320^3   (~ -7.5e-13)
- C23: 355/113 - pi   (~2.7e-7)
- C24: e - 2721/1001   (~1e-7)
- C25: e^{pi sqrt 37} - 199148648   (~ -2e-5)
- C26: exp(log2 + log3) - 6 + 10^-50
- C27: q - 1167304/10^6   (implicit root, ~ -3e-7)
- C28: sqrt2 + sqrt3 - pi   (~0.0047)
- C29: log(exp(4i)) - 4i   (other branch)
- C30: exp(10^-300) - 1 - 10^-300   (~5e-601, budget 400 digits)

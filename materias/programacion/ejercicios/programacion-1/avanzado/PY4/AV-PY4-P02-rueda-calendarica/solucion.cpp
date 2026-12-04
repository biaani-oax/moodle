// AV-PY4-P02 · Rueda calendárica: solución de referencia en C++ (g++ -std=gnu++20 -O2)
#include <bits/stdc++.h>
using namespace std;

long long mcd(long long a, long long b) {
    return b == 0 ? a : mcd(b, a % b);   // Euclides, recursivo
}

long long mcm(long long a, long long b) {
    return a / mcd(a, b) * b;            // primero divide: así no se desborda
}

int main() {
    long long a, b;
    cin >> a >> b;
    cout << mcm(a, b) << '\n';
    return 0;
}

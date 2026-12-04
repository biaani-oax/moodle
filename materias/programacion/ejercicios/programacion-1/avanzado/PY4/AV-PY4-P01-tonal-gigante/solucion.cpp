// AV-PY4-P01 · Tonal gigante: solución de referencia en C++ (g++ -std=gnu++20 -O2)
#include <bits/stdc++.h>
using namespace std;

// Una función que regresa dos valores: usamos pair.
pair<long long, long long> fecha(long long d) {
    return {(d - 1) % 13 + 1, (d - 1) % 20 + 1};
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        long long d;          // int NO alcanza: d llega a 10^18
        cin >> d;
        auto [numero, signo] = fecha(d);
        cout << numero << ' ' << signo << '\n';
    }
    return 0;
}

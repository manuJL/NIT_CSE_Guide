#include <iostream>
#include <string>
using namespace std;

string crc(string m, const string& g) {            // remainder of m * 2^r
    size_t r = g.size() - 1, n = m.size();
    m += string(r, '0');
    for (size_t i = 0; i < n; i++)
        if (m[i] == '1')
            for (size_t j = 0; j < g.size(); j++)
                m[i + j] = (m[i + j] == g[j]) ? '0' : '1';
    return m.substr(n);
}
string hamming(const string& d) {                  // places counted from the right
    int k = d.size(), r = 0;
    while ((1 << r) < k + r + 1) r++;
    int n = k + r, next = k - 1, parity = 0;
    string c(n + 1, '0');
    for (int p = 1; p <= n; p++)
        if (p & (p - 1)) {                         // not a power of 2: data
            c[p] = d[next--];
            if (c[p] == '1') parity ^= p;
        }
    for (int i = 0; i < r; i++)                    // places 1, 2, 4, 8: parity
        c[1 << i] = ((parity >> i) & 1) ? '1' : '0';
    return string(c.rbegin(), c.rend() - 1);
}
int wrongPlace(const string& w) {                  // 0 = no error found
    int s = 0, n = w.size();
    for (int p = 1; p <= n; p++) if (w[n - p] == '1') s ^= p;
    return s;
}
int main() {
    string m = "1011001001001011", c = crc(m, "100000111");
    cout << "CRC-8 of " << m << " = " << c << "\n";
    cout << "CRC of 10011101 with x^3+1 = " << crc("10011101", "1001") << "\n";
    string w = hamming("1101011010");
    cout << "Hamming code of 1101011010 = " << w << "\n";
    w[w.size() - 6] ^= 1;                          // damage place 6
    cout << "damaged: " << w << " -> wrong place " << wrongPlace(w) << "\n";
}

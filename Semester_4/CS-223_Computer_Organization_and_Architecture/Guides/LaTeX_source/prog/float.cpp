#include <iostream>
#include <bitset>
#include <cstring>
#include <cstdint>
using namespace std;
int main() {
    for (float f : {13.0f, -0.125f, -7.5f, 0.1f}) {
        uint32_t x; memcpy(&x, &f, 4);
        cout << f << "  sign " << (x >> 31) << "  exponent " << bitset<8>(x >> 23)
             << "  fraction " << bitset<23>(x) << "\n";
    }
}

#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;

string dotted(uint32_t a) {
    return to_string(a >> 24) + "." + to_string(a >> 16 & 255) + "." +
           to_string(a >> 8 & 255) + "." + to_string(a & 255);
}
int main() {                      // CS-324, May 2022, Q3(b): 204.15.5.0/24
    uint32_t next = 204u << 24 | 15u << 16 | 5u << 8;
    vector<pair<int, string>> need = {{14,"netA"}, {28,"netB"}, {2,"netC"}, {7,"netD"}, {28,"netE"}};
    stable_sort(need.begin(), need.end(), [](auto& a, auto& b) { return a.first > b.first; });
    for (auto& [hosts, name] : need) {
        int bits = 2;                                 // smallest useful block: 4 addresses
        while ((1 << bits) < hosts + 2) bits++;       // +2: network and broadcast address
        uint32_t size = 1u << bits;
        cout << name << "  " << dotted(next) << "/" << 32 - bits << "  mask " << dotted(~(size - 1))
             << "  hosts " << dotted(next + 1) << " to " << dotted(next + size - 2)
             << "  broadcast " << dotted(next + size - 1) << "\n";
        next += size;
    }
    cout << "first free address " << dotted(next) << "\n";
}

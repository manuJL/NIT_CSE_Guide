#include <iostream>
#include <vector>
#include <list>
#include <algorithm>
using namespace std;
// blocks = number of lines, ways = lines in one set; LRU inside a set
int hits(const vector<int>& addr, int blocks, int ways, int blockSize) {
    int sets = blocks / ways, h = 0;
    vector<list<int>> cache(sets);              // front = least recently used
    for (int a : addr) {
        int block = a / blockSize;
        list<int>& s = cache[block % sets];     // set number = block mod sets
        auto it = find(s.begin(), s.end(), block);
        if (it != s.end()) { h++; s.erase(it); }
        else if ((int)s.size() == ways) s.pop_front();
        s.push_back(block);
    }
    return h;
}
int main() {
    vector<int> addr = {0x3000, 0x3004, 0x3008, 0x300C, 0x30F4, 0x30F0,
                        0x3000, 0x3004, 0x3018, 0x301C, 0x304C, 0x30F4};
    cout << "12 references, 8 lines of 4 bytes\n";
    cout << "direct mapped     : " << hits(addr, 8, 1, 4) << " hits\n";
    cout << "2-way set assoc.  : " << hits(addr, 8, 2, 4) << " hits\n";
    cout << "4-way set assoc.  : " << hits(addr, 8, 4, 4) << " hits\n";
    cout << "fully associative : " << hits(addr, 8, 8, 4) << " hits\n";
}

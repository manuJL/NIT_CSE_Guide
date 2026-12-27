#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
int run(const vector<int>& ref, int f, char how) {
    vector<int> fr;                    // FIFO: oldest first.  LRU: least recent first.
    int faults = 0;
    for (size_t i = 0; i < ref.size(); i++) {
        auto it = find(fr.begin(), fr.end(), ref[i]);
        if (it != fr.end()) {          // hit
            if (how == 'L') { fr.erase(it); fr.push_back(ref[i]); }
            continue;
        }
        faults++;
        if ((int)fr.size() == f) {     // memory full: choose a victim
            auto victim = fr.begin();
            if (how == 'O') {          // Optimal: next use is farthest away
                long far = -1;
                for (auto p = fr.begin(); p != fr.end(); ++p) {
                    long d = find(ref.begin() + i, ref.end(), *p) - ref.begin();
                    if (d > far) { far = d; victim = p; }
                }
            }
            fr.erase(victim);
        }
        fr.push_back(ref[i]);
    }
    return faults;
}
int main() {
    vector<int> ref = {1,2,3,4,2,1,5,6,2,1,2,3,7,6,3,2,1,2,3,6};
    cout << "frames  FIFO  LRU  Optimal\n";
    for (int f = 1; f <= 7; f++)
        cout << "   " << f << "     " << run(ref,f,'F') << "    " << run(ref,f,'L') << "    " << run(ref,f,'O') << "\n";
}

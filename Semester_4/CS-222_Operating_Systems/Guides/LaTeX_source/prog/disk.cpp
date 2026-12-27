#include <iostream>
#include <vector>
#include <algorithm>
#include <cstdlib>
using namespace std;
int travel(int head, const vector<int>& order) {
    int sum = 0;
    for (int c : order) { sum += abs(c - head); head = c; }
    return sum;
}
int main() {
    int head = 53, last = 199;
    vector<int> q = {98, 183, 37, 122, 14, 124, 65, 67};
    cout << "FCFS   " << travel(head, q) << "\n";
    vector<int> rest = q, order; int h = head;
    while (!rest.empty()) {                       // SSTF: nearest request next
        auto it = min_element(rest.begin(), rest.end(),
                  [&](int a, int b) { return abs(a - h) < abs(b - h); });
        h = *it; order.push_back(h); rest.erase(it);
    }
    cout << "SSTF   " << travel(head, order) << "\n";
    vector<int> up, down;
    for (int c : q) (c >= head ? up : down).push_back(c);
    sort(up.begin(), up.end()); sort(down.begin(), down.end());
    vector<int> rdown(down.rbegin(), down.rend());
    auto join = [](vector<int> a, vector<int> m, const vector<int>& b) {
        a.insert(a.end(), m.begin(), m.end()); a.insert(a.end(), b.begin(), b.end()); return a; };
    cout << "SCAN   " << travel(head, join(up, {last}, rdown)) << "\n";
    cout << "LOOK   " << travel(head, join(up, {}, rdown)) << "\n";
    cout << "C-SCAN " << travel(head, join(up, {last, 0}, down)) << "\n";
    cout << "C-LOOK " << travel(head, join(up, {}, down)) << "\n";
}

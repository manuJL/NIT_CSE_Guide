#include <iostream>
#include <vector>
#include <list>
#include <set>
#include <map>
#include <algorithm>
using namespace std;
int main() {
    vector<int> v = {5, 2, 8, 2};
    v.push_back(1);
    sort(v.begin(), v.end());                                    // an algorithm works on iterators
    for (vector<int>::iterator it = v.begin(); it != v.end(); ++it) cout << *it << " ";
    cout << "| twos: " << count(v.begin(), v.end(), 2) << endl;
    list<int> l = {3, 1, 2}; l.push_front(9); l.sort();
    for (int x : l) cout << x << " ";
    cout << endl;
    set<int> s = {30, 10, 20, 10};                               // sorted, no doubles
    s.insert(15); s.erase(30);
    for (int x : s) cout << x << " ";
    cout << "| has 20? " << s.count(20) << endl;
    map<string, int> m; m["Asha"] = 91; m["Ravi"] = 78; m["Asha"]++;
    for (auto& p : m) cout << p.first << "=" << p.second << " ";
    cout << endl;
}

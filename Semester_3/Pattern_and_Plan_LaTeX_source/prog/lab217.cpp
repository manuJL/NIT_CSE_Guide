#include <algorithm>
#include <fstream>
#include <iostream>
#include <iterator>
#include <stdexcept>
#include <vector>
using namespace std;

template <typename T>
int linearSearch(const vector<T>& a, const T& key) {       // experiment 7
    for (size_t i = 0; i < a.size(); i++) if (a[i] == key) return i;
    throw runtime_error("value not found");
}

vector<int> readFile(const string& name) {
    ifstream in(name);
    if (!in) throw runtime_error("cannot open " + name);
    return vector<int>(istream_iterator<int>(in), istream_iterator<int>());
}

int main() {
    ofstream("Source1") << "2 5 9";                         // experiment 6
    ofstream("Source2") << "1 5 7 12";
    vector<int> a = readFile("Source1"), b = readFile("Source2"), c;
    merge(a.begin(), a.end(), b.begin(), b.end(), back_inserter(c));
    ofstream out("Target");
    for (int v : c) { out << v << " "; cout << v << " "; }
    cout << "\n";
    cout << "find 9 at index " << find(c.begin(), c.end(), 9) - c.begin() << "\n";
    cout << "count of 5: " << count(c.begin(), c.end(), 5) << "\n";  // 8 and 9
    try { cout << linearSearch(c, 7) << "\n"; cout << linearSearch(c, 100) << "\n"; }
    catch (const exception& e) { cout << "error: " << e.what() << "\n"; }
}

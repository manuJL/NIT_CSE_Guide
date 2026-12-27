#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;

class SymbolTable {
    vector<unordered_map<string, string>> scope;           // one hash table per open block
public:
    void open()  { scope.emplace_back(); }
    void close() { scope.pop_back(); }
    void insert(const string& name, const string& type) {
        if (!scope.back().emplace(name, type).second)
            cout << "  semantic error: " << name << " is declared twice\n";
    }
    void lookup(const string& name) const {
        for (int k = scope.size() - 1; k >= 0; k--) {      // innermost scope first
            auto it = scope[k].find(name);
            if (it != scope[k].end()) { cout << "  " << name << ": " << it->second << " (level " << k << ")\n"; return; }
        }
        cout << "  semantic error: " << name << " is not declared\n";
    }
};
int main() {                                               // program of CSD-314, Dec 2014, Q4(a)
    SymbolTable t;
    t.open(); t.insert("x", "integer"); t.insert("y", "integer");
    t.open(); t.insert("x", "boolean"); t.insert("a", "boolean");
    t.open(); t.insert("x", "real");    t.insert("y", "real"); t.insert("z", "real");
    cout << "inside Q:\n"; for (string s : {"x", "y", "a"}) t.lookup(s);
    t.close();
    cout << "inside P:\n"; for (string s : {"x", "y", "z"}) t.lookup(s);
    t.close();
}

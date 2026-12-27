#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
// one letter per symbol: capital = nonterminal, # = epsilon.  P stands for E', Q for T', i for id
map<char, vector<string>> G = {{'E', {"TP"}}, {'P', {"+TP", "#"}}, {'T', {"FQ"}}, {'Q', {"*FQ", "#"}}, {'F', {"(E)", "i"}}};
map<char, set<char>> first, follow;

set<char> firstOf(const string& s, size_t from = 0) {      // FIRST of a string of symbols
    set<char> r;
    for (size_t k = from; k < s.size(); k++) {
        if (s[k] == '#') continue;
        if (!isupper(s[k])) { r.insert(s[k]); return r; }
        for (char c : first[s[k]]) if (c != '#') r.insert(c);
        if (!first[s[k]].count('#')) return r;
    }
    r.insert('#');
    return r;
}
int main() {
    bool change = true;
    while (change) {
        change = false;
        for (auto& [A, rules] : G) for (auto& rule : rules)
            for (char c : firstOf(rule)) change |= first[A].insert(c).second;
    }
    follow['E'].insert('$');
    for (change = true; change; ) {
        change = false;
        for (auto& [A, rules] : G) for (auto& rule : rules)
            for (size_t k = 0; k < rule.size(); k++) if (isupper(rule[k]))
                for (char c : firstOf(rule, k + 1)) {
                    if (c != '#') change |= follow[rule[k]].insert(c).second;
                    else for (char d : set<char>(follow[A])) change |= follow[rule[k]].insert(d).second;
                }
    }
    for (char A : string("EPTQF")) {
        cout << A << "  FIRST {";
        for (char c : first[A]) cout << " " << c;
        cout << " }  FOLLOW {";
        for (char c : follow[A]) cout << " " << c;
        cout << " }\n";
        for (auto& rule : G[A]) {                          // entries of the LL(1) table
            set<char> f = firstOf(rule);
            if (f.count('#')) { f.erase('#'); f.insert(follow[A].begin(), follow[A].end()); }
            for (char t : f) cout << "     M[" << A << "," << t << "] = " << A << "->" << rule << "\n";
        }
    }
}

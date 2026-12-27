#include <iostream>
#include <map>
#include <string>
#include <tuple>
using namespace std;
int main() {
    // (state, symbol read) -> (new state, symbol written, move).  '_' = blank
    map<pair<int,char>, tuple<int,char,int>> d = {
        {{0,'1'},{0,'1',1}},  {{0,'0'},{0,'0',1}},  {{0,'_'},{1,'_',-1}},
        {{1,'1'},{2,'_',-1}}, {{1,'0'},{9,'_',0}},
        {{2,'1'},{2,'1',-1}}, {{2,'0'},{2,'0',-1}}, {{2,'_'},{3,'_',1}},
        {{3,'1'},{0,'_',1}}};
    string tape = "_1111011__";            // 4 - 2
    int head = 1, q = 0, steps = 0;
    while (q != 9) {                       // state 9 = final state
        auto [nq, w, mv] = d.at({q, tape[head]});
        tape[head] = w; head += mv; q = nq; steps++;
        if (q == 0 && w == '_') cout << "after one round: " << tape << "\n";
    }
    cout << "result:          " << tape << "  in " << steps << " moves\n";
}

#include <iostream>
#include <fstream>
#include <string>
using namespace std;
void vowelwords() {
    ifstream in("FIRST.TXT"); ofstream out("SECOND.TXT"); string w;
    while (in >> w)                                              // one word at a time
        if (string("aeiou").find(w[0]) != string::npos) out << w << " ";
}
int main() {
    ofstream("FIRST.TXT") << "an old man sat under Every umbrella in Delhi";
    vowelwords();
    ifstream f("SECOND.TXT"); string line; getline(f, line); cout << line << endl;
}

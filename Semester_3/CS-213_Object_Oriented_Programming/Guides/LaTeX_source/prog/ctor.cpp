#include <iostream>
#include <cstring>
using namespace std;
class Text {
    char* s;
public:
    Text()               { s = new char[1]; s[0] = '\0'; cout << "default\n"; }
    Text(const char* t)  { s = new char[strlen(t) + 1]; strcpy(s, t); cout << "parameterised " << s << "\n"; }
    Text(const Text& o)  { s = new char[strlen(o.s) + 1]; strcpy(s, o.s); cout << "copy of " << s << "\n"; }
    ~Text()              { cout << "destructor " << s << "\n"; delete[] s; }
};
int main() {
    Text a;
    Text b("NIT");
    Text c = b;                               // the copy constructor
    { Text d("inner"); }                      // d dies at this bracket
    cout << "end of main\n";
}

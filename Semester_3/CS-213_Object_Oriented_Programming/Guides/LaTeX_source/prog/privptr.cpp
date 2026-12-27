#include <iostream>
using namespace std;
class Box {
    int secret = 42;
    friend void peek(const Box& b);              // the class itself gives permission
};
void peek(const Box& b) { cout << b.secret << endl; }
int main() {
    Box b;
    peek(b);                                     // the correct way: a friend function
    int* p = (int*)&b; *p = 99;                  // a trick: point at the memory of the object
    peek(b);                                     // it works here, but it breaks data hiding
}

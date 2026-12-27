#include <iostream>
using namespace std;
class Base1 { public: Base1() { cout << " Hello" << endl; } };
class Base2 { public: Base2() { cout << "World" << endl; } };
class Derived : public Base1, public Base2 { public: Derived() { cout << "Hello World" << endl; } };
int& fun() { static int a = 10; return a; }
int main() {
    Derived d;
    int& y = fun(); y = y + 30; cout << fun() << endl;
    float x = 5.999; float *p, *z; p = &x; z = p;
    cout << x << "," << *(&x) << "," << *p << "," << *z << "\n";
    int a = 32, *ptr = &a; char ch = 'A', &cho = ch;
    cho += a; *ptr += ch; cout << a << "," << ch << endl;
}

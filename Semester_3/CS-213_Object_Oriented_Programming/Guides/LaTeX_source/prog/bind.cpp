#include <iostream>
using namespace std;
class Base { public: void f() { cout << "Base f  "; }  virtual void g() { cout << "Base g" << endl; } };
class Derived : public Base { public: void f() { cout << "Derived f  "; }  void g() override { cout << "Derived g" << endl; } };
int main() {
    Derived d; Base* p = &d;
    p->f();                          // not virtual: the type of the pointer decides
    p->g();                          // virtual: the real object decides
    d.f(); d.g();
}

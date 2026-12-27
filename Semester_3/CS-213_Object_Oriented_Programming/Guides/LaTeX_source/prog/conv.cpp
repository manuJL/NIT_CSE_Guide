#include <iostream>
using namespace std;
class Feet {                                     // feet and inches
    int ft; double in;
public:
    Feet(int f = 0, double i = 0) : ft(f), in(i) {}
    double totalInches() const { return ft * 12 + in; }
    void show() const { cout << ft << " ft " << in << " in" << endl; }
};
class Metre {                                    // metres and centimetres
    int m; double cm;
public:
    Metre(int a = 0, double b = 0) : m(a), cm(b) {}
    Metre(double metres) { m = (int)metres; cm = (metres - m) * 100; }   // basic type -> class
    operator double() const { return m + cm / 100; }                     // class -> basic type
    Metre(const Feet& f) { double t = f.totalInches() * 2.54; m = (int)(t / 100); cm = t - m * 100; }  // class -> class
    operator Feet() const { double t = (m * 100 + cm) / 2.54; int f = (int)(t / 12); return Feet(f, t - f * 12); }
    void show() const { cout << m << " m " << cm << " cm" << endl; }
};
int main() {
    Metre a = 2.5;      a.show();                // basic to class
    double d = a;       cout << d << endl;       // class to basic
    Metre b = Metre(Feet(5, 10)); b.show();      // class to class
    Feet f = b.operator Feet();   f.show();      // and back
}

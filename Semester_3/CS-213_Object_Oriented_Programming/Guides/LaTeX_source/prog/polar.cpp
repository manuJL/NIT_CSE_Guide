#include <iostream>
#include <cmath>
using namespace std;
class Rect { double x, y; public: Rect(double a, double b) : x(a), y(b) {} void show() { cout << "x=" << x << " y=" << y << endl; } };
class Polar { double r, deg; public: Polar(double a, double b) : r(a), deg(b) {}
    operator Rect() const { double t = deg * M_PI / 180; return Rect(r * cos(t), r * sin(t)); } };
int main() { Rect p = Polar(10, 30); p.show(); }

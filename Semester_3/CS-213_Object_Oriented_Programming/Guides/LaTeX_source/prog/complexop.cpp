#include <iostream>
using namespace std;
class Complex {
    double re, im;
public:
    Complex(double r = 0, double i = 0) : re(r), im(i) {}
    Complex operator+(const Complex& b) const { return Complex(re + b.re, im + b.im); }
    Complex operator-() const { return Complex(-re, -im); }               // unary minus
    Complex& operator++() { ++re; return *this; }                         // prefix  ++c
    Complex operator++(int) { Complex old = *this; ++re; return old; }    // postfix c++
    friend ostream& operator<<(ostream& out, const Complex& c) { return out << c.re << (c.im < 0 ? "" : "+") << c.im << "i"; }
    friend istream& operator>>(istream& in, Complex& c) { return in >> c.re >> c.im; }
};
int main() {
    Complex a(2, 3), b(1, -5);
    cout << a + b << "  " << -a << endl;
    Complex c = a++; cout << c << "  " << a << "  " << ++a << endl;
}

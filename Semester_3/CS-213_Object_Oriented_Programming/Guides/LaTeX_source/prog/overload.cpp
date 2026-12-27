#include <iostream>
using namespace std;
int    maxOf3(int a, int b, int c)          { int m = a; if (b > m) m = b; if (c > m) m = c; return m; }
double maxOf3(double a, double b, double c) { double m = a; if (b > m) m = b; if (c > m) m = c; return m; }
int    maxOf3(int a, int b)                 { return a > b ? a : b; }
int main() {
    cout << maxOf3(4, 9, 7) << endl;          // calls the int version
    cout << maxOf3(4.5, 1.2, 3.9) << endl;    // calls the double version
    cout << maxOf3(3, 8) << endl;             // calls the version with two values
}

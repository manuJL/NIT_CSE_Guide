#include <iostream>
using namespace std;

struct Color { double a, b, c; };                    // each part from 0 to 1

Color rgbToCmy(Color v) { return {1 - v.a, 1 - v.b, 1 - v.c}; }
Color cmyToRgb(Color v) { return {1 - v.a, 1 - v.b, 1 - v.c}; }

int main() {
    Color rgb = {1.0, 0.6, 0.2};                     // orange
    Color cmy = rgbToCmy(rgb), back = cmyToRgb(cmy);
    cout << "C=" << cmy.a << " M=" << cmy.b << " Y=" << cmy.c << "\n";
    cout << "R=" << back.a << " G=" << back.b << " B=" << back.c << "\n";
}

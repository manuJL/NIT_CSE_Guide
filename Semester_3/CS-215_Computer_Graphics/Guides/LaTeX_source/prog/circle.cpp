#include <iostream>
using namespace std;

void midpointCircle(int xc, int yc, int r) {
    int x = 0, y = r, p = 1 - r;
    while (x <= y) {                     // one octant, from the top to 45 degrees
        cout << "(" << xc + x << "," << yc + y << ") p=" << p << "\n";
        // a real program plots the 8 points (xc+-x, yc+-y), (xc+-y, yc+-x) here
        x++;
        if (p < 0) p += 2 * x + 1;
        else { y--; p += 2 * x + 1 - 2 * y; }
    }
}

int main() { midpointCircle(50, 50, 10); }

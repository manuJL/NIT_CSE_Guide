#include <cmath>
#include <cstdlib>
#include <iostream>
#include <utility>
using namespace std;

void dda(int x1, int y1, int x2, int y2) {
    int dx = x2 - x1, dy = y2 - y1;
    int steps = max(abs(dx), abs(dy));
    if (steps == 0) { cout << "(" << x1 << "," << y1 << ")\n"; return; }
    double x = x1, y = y1;
    double xinc = double(dx) / steps, yinc = double(dy) / steps;
    for (int k = 0; k <= steps; k++) {
        cout << "(" << lround(x) << "," << lround(y) << ") ";
        x += xinc;                       // real numbers and rounding
        y += yinc;
    }
    cout << "\n";
}

void bresenham(int x1, int y1, int x2, int y2) {
    int dx = abs(x2 - x1), dy = abs(y2 - y1);
    int sx = x2 >= x1 ? 1 : -1, sy = y2 >= y1 ? 1 : -1;
    bool steep = dy > dx;                // steep line: y is the driving axis
    if (steep) swap(dx, dy);
    int p = 2 * dy - dx, x = x1, y = y1;
    cout << "(" << x << "," << y << ") ";
    for (int k = 0; k < dx; k++) {
        if (p >= 0) {                    // both axes move
            x += sx; y += sy;
            p += 2 * dy - 2 * dx;
        } else {                         // only the driving axis moves
            if (steep) y += sy; else x += sx;
            p += 2 * dy;
        }
        cout << "(" << x << "," << y << ") ";
    }
    cout << "\n";
}

int main() {
    dda(0, 0, 6, 6);
    dda(2, 0, 0, 10);
    bresenham(9, 18, 14, 22);
    bresenham(5, 5, 13, 9);
    bresenham(1, 2, 7, 6);
    bresenham(5, 8, 9, 5);
    bresenham(0, 1, 4, 8);
    bresenham(20, 10, 30, 5);
}

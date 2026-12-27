#include <iostream>
using namespace std;

const double XMIN = 1, YMIN = 2, XMAX = 9, YMAX = 8;
enum { LEFT = 1, RIGHT = 2, BOTTOM = 4, TOP = 8 };   // code: top bottom right left

int code(double x, double y) {
    int c = 0;
    if (x < XMIN) c |= LEFT;   else if (x > XMAX) c |= RIGHT;
    if (y < YMIN) c |= BOTTOM; else if (y > YMAX) c |= TOP;
    return c;
}

void clip(double x1, double y1, double x2, double y2) {
    int a = code(x1, y1), b = code(x2, y2);
    while (true) {
        if ((a | b) == 0) {                          // both ends inside
            cout << "visible (" << x1 << "," << y1 << ") to ("
                 << x2 << "," << y2 << ")\n";
            return;
        }
        if (a & b) { cout << "invisible\n"; return; } // both on one outer side
        int c = a ? a : b;                            // take an outside end
        double x, y;
        if (c & TOP)         { y = YMAX; x = x1 + (x2 - x1) * (y - y1) / (y2 - y1); }
        else if (c & BOTTOM) { y = YMIN; x = x1 + (x2 - x1) * (y - y1) / (y2 - y1); }
        else if (c & RIGHT)  { x = XMAX; y = y1 + (y2 - y1) * (x - x1) / (x2 - x1); }
        else                 { x = XMIN; y = y1 + (y2 - y1) * (x - x1) / (x2 - x1); }
        if (c == a) { x1 = x; y1 = y; a = code(x1, y1); }
        else        { x2 = x; y2 = y; b = code(x2, y2); }
    }
}

int main() {
    clip(-1, 7, 11, 1);
    clip(2, 6, 8, 5);
    clip(8, 10, 15, 4);
}

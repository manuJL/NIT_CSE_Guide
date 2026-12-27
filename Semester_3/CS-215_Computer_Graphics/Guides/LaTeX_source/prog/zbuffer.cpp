#include <iostream>
#include <limits>
#include <string>
#include <vector>
using namespace std;

struct Rect { int x1, y1, x2, y2; double A, B, D; char color; };  // z = A x + B y + D

int main() {
    const int W = 12, H = 6;
    vector<vector<double>> depth(H, vector<double>(W, numeric_limits<double>::infinity()));
    vector<string> frame(H, string(W, '.'));
    vector<Rect> objects = {
        {1, 1, 7, 4, 0, 0, 5, 'a'},                  // a wall at the distance 5
        {4, 0, 10, 3, 0.5, 0, 1.5, 'b'}              // a sloping wall
    };
    for (auto& r : objects)
        for (int y = r.y1; y <= r.y2; y++)
            for (int x = r.x1; x <= r.x2; x++) {
                double z = r.A * x + r.B * y + r.D;
                if (z < depth[y][x]) {               // nearer than before?
                    depth[y][x] = z;
                    frame[y][x] = r.color;
                }
            }
    for (int y = H - 1; y >= 0; y--) cout << frame[y] << "\n";
}

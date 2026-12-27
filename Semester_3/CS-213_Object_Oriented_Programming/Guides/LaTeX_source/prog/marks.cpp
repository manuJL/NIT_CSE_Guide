#include <iostream>
#include <string>
#include <vector>
using namespace std;
class Marks {
protected:
    int roll; string name; double marks;
public:
    Marks(int r, string n, double m) : roll(r), name(n), marks(m) {}
    double get() const { return marks; }
};
class Physics     : public Marks { public: using Marks::Marks; };    // use the constructor of Marks
class Chemistry   : public Marks { public: using Marks::Marks; };
class Mathematics : public Marks { public: using Marks::Marks; };
int main() {
    int n; cin >> n;
    double sum = 0; static int nextRoll = 1;
    for (int i = 0; i < n; i++) {
        string name; double p, c, m; cin >> name >> p >> c >> m;
        int roll = nextRoll++;                                        // given automatically
        Physics ph(roll, name, p); Chemistry ch(roll, name, c); Mathematics ma(roll, name, m);
        double total = ph.get() + ch.get() + ma.get(); sum += total;
        cout << roll << " " << name << " total " << total << endl;
    }
    cout << "class average " << sum / n << endl;
}

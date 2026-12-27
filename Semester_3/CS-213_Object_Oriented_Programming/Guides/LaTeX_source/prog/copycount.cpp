#include <iostream>
using namespace std;
class Apple { public: Apple() {} Apple(const Apple&) { cout << "copy "; } };
Apple func(Apple u) { Apple w = u; return w; }   // the paper prints "v" by mistake for u
int main() {
    Apple x;
    Apple y = func(x); cout << "| ";
    Apple z = func(y); cout << endl;
}

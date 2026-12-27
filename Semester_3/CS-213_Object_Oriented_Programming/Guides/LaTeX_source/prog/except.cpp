#include <iostream>
#include <stdexcept>
using namespace std;
class NegativeError {};                          // our own exception type
double divide(int a, int b) {
    if (b == 0) throw runtime_error("division by zero");
    if (a < 0)  throw NegativeError();
    if (b > 100) throw b;                        // any type can be thrown
    return (double)a / b;
}
void test(int a, int b) {
    try { cout << divide(a, b) << endl; }
    catch (const runtime_error& e) { cout << "error: " << e.what() << endl; }
    catch (NegativeError)          { cout << "negative number" << endl; }
    catch (...)                    { cout << "some other exception" << endl; }   // must be last
}
int main() {
    test(7, 2); test(7, 0); test(-1, 5); test(1, 500);
    try {
        try { throw 5; }
        catch (int x) { cout << "inner " << x << endl; throw; }                  // throw it again
    } catch (int x) { cout << "outer " << x << endl; }
}

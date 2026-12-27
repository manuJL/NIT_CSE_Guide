#include <iostream>
#include <string>
using namespace std;
class Account {
private:                                  // hidden: only member functions may touch it
    string owner; double balance;
public:
    Account(string o, double b) : owner(o), balance(b) {}
    bool withdraw(double x) {             // the only way to take money out
        if (x <= 0 || x > balance) return false;
        balance -= x; return true;
    }
    double getBalance() const { return balance; }
};
int main() {
    Account a("Asha", 1000);
    cout << a.withdraw(300) << " " << a.getBalance() << endl;
    cout << a.withdraw(5000) << " " << a.getBalance() << endl;
    // a.balance = 1000000;               // error: 'balance' is private
}

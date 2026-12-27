#include <iostream>
#include <string>
#include <cctype>
using namespace std;
struct Stack {                       // array stack; top = -1 means empty
    int a[100]; int top = -1;
    void push(int x) { if (top == 99) { cout << "overflow\n"; return; } a[++top] = x; }
    int  pop()       { if (top == -1) { cout << "underflow\n"; return 0; } return a[top--]; }
    int  peek()      { return a[top]; }
    bool empty()     { return top == -1; }
};
int prec(char c) { return c == '^' ? 3 : (c == '*' || c == '/') ? 2 : (c == '+' || c == '-') ? 1 : 0; }
string toPostfix(string s) {
    Stack st; string out;
    for (char c : s) {
        if (isalnum(c)) out += c;                 // operand: straight to the output
        else if (c == '(') st.push(c);
        else if (c == ')') {
            while (st.peek() != '(') out += (char)st.pop();
            st.pop();                             // throw the '(' away
        } else {                                  // operator
            while (!st.empty() && (prec(st.peek()) > prec(c) ||
                   (prec(st.peek()) == prec(c) && c != '^'))) out += (char)st.pop();
            st.push(c);
        }
    }
    while (!st.empty()) out += (char)st.pop();
    return out;
}
int evalPostfix(string s) {                       // one-digit operands
    Stack st;
    for (char c : s) {
        if (isdigit(c)) st.push(c - '0');
        else {
            int b = st.pop(), a = st.pop();       // first pop is the RIGHT operand
            st.push(c == '+' ? a + b : c == '-' ? a - b : c == '*' ? a * b : a / b);
        }
    }
    return st.pop();
}
int main() {
    cout << toPostfix("((A+B)/D)^((E-F)*G)") << endl;
    cout << toPostfix("A+B*C-D") << endl;
    string p = toPostfix("4+8*5/(7-6)");
    cout << p << " = " << evalPostfix(p) << endl;
}

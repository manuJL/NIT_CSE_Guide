#include <cstdio>
#include <functional>
#include <queue>
#include <random>
#include <vector>
using namespace std;

struct Event { double time; char type; };                  // 'A' arrival, 'D' departure
struct Later { bool operator()(const Event& a, const Event& b) const { return a.time > b.time; } };

// Single server, n customers. gap() and serve() give the next times.
void simulate(const char* name, int n, function<double()> gap, function<double()> serve) {
    priority_queue<Event, vector<Event>, Later> fel;       // future event list
    queue<double> line;                                    // arrival times of waiting people
    double clock = 0, busyTime = 0, waitSum = 0; bool busy = false; int arrived = 0;
    fel.push({0, 'A'});
    while (!fel.empty()) {
        Event e = fel.top(); fel.pop();                    // next event
        if (busy) busyTime += e.time - clock;
        clock = e.time;                                    // the clock jumps
        if (e.type == 'A') {
            line.push(clock);
            if (++arrived < n) fel.push({clock + gap(), 'A'});
        } else busy = false;
        if (!busy && !line.empty()) {                      // start a service
            waitSum += clock - line.front(); line.pop(); busy = true;
            fel.push({clock + serve(), 'D'});
        }
    }
    printf("%-14s end %.1f  mean wait %.3f  server busy %.3f\n",
           name, clock, waitSum / n, busyTime / clock);
}
int main() {
    vector<double> iat = {3, 2, 6, 4, 4, 5, 8}, st = {3, 5, 5, 8, 4, 6, 2, 3};
    size_t i = 0, j = 0;
    simulate("grocery store", 8, [&] { return iat[i++]; }, [&] { return st[j++]; });

    mt19937 g(1);
    exponential_distribution<double> A(1 / 5.0), S(1 / 4.0); // means 5 and 4 minutes
    simulate("M/M/1", 1000000, [&] { return A(g); }, [&] { return S(g); });
    printf("theory: mean wait %.3f, busy %.3f\n", 0.2 / (0.25 * (0.25 - 0.2)), 0.2 / 0.25);
}

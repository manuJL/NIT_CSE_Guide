#include <cstdio>
#include <queue>
#include <vector>
using namespace std;

struct Task { char name; int arrive, run, prio; };         // small prio = important
struct Urgent { bool operator()(const Task& a, const Task& b) const {
    return a.prio != b.prio ? a.prio > b.prio : a.arrive > b.arrive; } };

int main() {
    vector<Task> in = {{'A', 0, 7, 3}, {'B', 2, 4, 1}, {'C', 3, 2, 2}, {'D', 12, 3, 1}};
    priority_queue<Task, vector<Task>, Urgent> ready;      // the priority queue
    size_t next = 0, done = 0; int busy = 0, sumTransit = 0, maxQueue = 0, clock = 0;
    int transitHist[4] = {0};                              // classes of 4 time units
    vector<int> left; for (Task& t : in) left.push_back(t.run);
    printf("CPU: ");
    for (; done < in.size(); clock++) {                    // time-oriented: one unit a step
        while (next < in.size() && in[next].arrive == clock) ready.push(in[next++]);
        maxQueue = max(maxQueue, (int)ready.size());
        if (ready.empty()) { putchar('.'); continue; }
        Task t = ready.top(); putchar(t.name); busy++;     // the most important one runs
        if (--left[t.name - 'A'] == 0) {
            int transit = clock + 1 - t.arrive;
            sumTransit += transit; transitHist[min(3, transit / 4)]++; done++; ready.pop();
        }
    }
    printf("\nutilization %.2f  mean transit time %.2f  longest list %d\n",
           (double)busy / clock, (double)sumTransit / in.size(), maxQueue);
    for (int k = 0; k < 4; k++)
        printf("transit %2d%s: %d\n", 4 * k, k < 3 ? "+" : " or more", transitHist[k]);
}

#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

long long bareiss_det(vector<vector<long long>> a) {
    int n = (int)a.size();
    long long prev = 1;
    int swaps = 0;
    for (int k = 0; k < n - 1; k++) {
        if (a[k][k] == 0) {
            bool swapped = false;
            for (int i = k + 1; i < n; i++) {
                if (a[i][k] != 0) {
                    swap(a[k], a[i]);
                    swaps++;
                    swapped = true;
                    break;
                }
            }
            if (!swapped) return 0;
        }
        for (int i = k + 1; i < n; i++)
            for (int j = k + 1; j < n; j++)
                a[i][j] = (a[i][j] * a[k][k] - a[i][k] * a[k][j]) / prev;
        prev = a[k][k];
    }
    long long det = a[n - 1][n - 1];
    return (swaps % 2) ? -det : det;
}

int main() {
    vector<vector<long long>> Q = {{1, 1}, {1, 0}};
    assert(bareiss_det(Q) == -1);
    cout << "Janus S1000 fixed Bareiss Det Q: " << bareiss_det(Q) << endl;

    vector<vector<long long>> sw = {{0, 1}, {1, 0}};
    cout << "Swap probe [[0,1],[1,0]] fixed kernel: " << bareiss_det(sw)
         << " (exact -1)" << endl;
    assert(bareiss_det(sw) == -1);

    vector<vector<long long>> sw3 = {{0, 2, 1}, {1, 0, 3}, {2, 1, 0}};
    cout << "Swap probe [[0,2,1],[1,0,3],[2,1,0]] fixed kernel: "
         << bareiss_det(sw3) << " (exact 13)" << endl;
    assert(bareiss_det(sw3) == 13);

    // Janus shear pair: forward then inverse returns the state exactly.
    long long q = 7, p = 5;
    q = q + p;
    q = q - p;
    assert(q == 7 && p == 5);
    return 0;
}

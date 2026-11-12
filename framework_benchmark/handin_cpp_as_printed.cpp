#include <iostream>
#include <vector>
#include <map>
#include <numeric>
#include <cstdint>
#include <cassert>

class JanusHardwareEmulation {
public:
    static int64_t bareiss_determinant(std::vector<std::vector<int64_t>> matrix) {
        size_t n = matrix.size();
        int64_t prev = 1;
        for (size_t k = 0; k < n - 1; ++k) {
            if (matrix[k][k] == 0) {
                bool swapped = false;
                for (size_t i = k + 1; i < n; ++i) {
                    if (matrix[i][k] != 0) {
                        std::swap(matrix[k], matrix[i]);
                        swapped = true;
                        break;
                    }
                }
                if (!swapped) return 0;
            }
            for (size_t i = k + 1; i < n; ++i) {
                for (size_t j = k + 1; j < n; ++j) {
                    int64_t num = matrix[i][j] * matrix[k][k] - matrix[i][k] * matrix[k][j];
                    matrix[i][j] = (k > 0) ? (num / prev) : num;
                }
            }
            prev = matrix[k][k];
        }
        return matrix[n - 1][n - 1];
    }
};

int main() {
    std::vector<std::vector<int64_t>> q_matrix = {{1, 1}, {1, 0}};
    int64_t det = JanusHardwareEmulation::bareiss_determinant(q_matrix);
    std::cout << "Janus S1000 Bareiss Det: " << det << std::endl;
    assert(det == -1);
    // desk addition: swap-forcing probe on the same printed kernel
    std::vector<std::vector<int64_t>> sw = {{0, 1}, {1, 0}};
    std::cout << "Swap probe [[0,1],[1,0]] printed kernel: " << JanusHardwareEmulation::bareiss_determinant(sw) << " (exact -1)" << std::endl;
    return 0;
}

// A private update target. Never installed or linked into the helper.
#include <fstream>

int main() {
    std::ofstream marker("started.txt");
    marker << "updated";
    marker.close();
    return marker ? 0 : 1;
}

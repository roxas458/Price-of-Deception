#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <array>

static std::uint32_t read32(const unsigned char* p) {
    return std::uint32_t(p[0]) | (std::uint32_t(p[1]) << 8) |
        (std::uint32_t(p[2]) << 16) | (std::uint32_t(p[3]) << 24);
}

int main(int argc, char** argv) {
    if (argc != 2) {
        std::cerr << "Usage: pod-spawn <all.spawn>\n";
        return 2;
    }
    try {
        std::ifstream input(argv[1], std::ios::binary | std::ios::ate);
        if (!input) throw std::runtime_error("Cannot open input");
        const auto end = input.tellg();
        if (end < 0) throw std::runtime_error("Cannot determine file size");
        auto remaining = static_cast<std::uint64_t>(end);
        input.seekg(0);
        while (remaining) {
            std::array<unsigned char, 8> header{};
            if (remaining < header.size() ||
                !input.read(reinterpret_cast<char*>(header.data()), header.size()))
                throw std::runtime_error("Truncated header");
            remaining -= header.size();
            const auto id = read32(header.data());
            const auto size = read32(header.data() + 4);
            if (size > remaining) throw std::runtime_error("Truncated payload");
            std::cout << "id=" << (id & 0x7fffffffu) << " size=" << size
                      << " compressed=" << bool(id & 0x80000000u) << '\n';
            if (!input.seekg(size, std::ios::cur)) throw std::runtime_error("Seek failed");
            remaining -= size;
        }
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}

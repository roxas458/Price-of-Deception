// Experimental adapter, only for trusted local game data.
#include "Common/Common.hpp"
#include "xrCore/xrCore.h"
#include "xrCore/lzhuf.h"
#include <vector>
#include <stdexcept>
#include <mutex>

namespace pod {
class CoreSession {
public:
    CoreSession() { Core.Initialize("POD Toolkit", nullptr, false); }
    ~CoreSession() { Core._destroy(); }
    CoreSession(const CoreSession&) = delete;
    CoreSession& operator=(const CoreSession&) = delete;
};

std::vector<unsigned char> decode_lz(std::vector<unsigned char> input) {
    constexpr size_t limit = 64u * 1024u * 1024u;
    if (input.size() < 4 || input.size() > limit)
        throw std::runtime_error("Invalid compressed block size");
    const auto declared = unsigned(input[0]) | (unsigned(input[1]) << 8) |
        (unsigned(input[2]) << 16) | (unsigned(input[3]) << 24);
    if (!declared || declared > limit)
        throw std::runtime_error("Invalid declared output size");
    static std::mutex mutex;
    std::lock_guard<std::mutex> lock(mutex);
    CoreSession session;
    u8* output = nullptr;
    size_t size = 0;
    struct Buffer { u8*& ptr; ~Buffer() { if (ptr) xr_free(ptr); } } buffer{output};
    if (!_decompressLZ(&output, &size, input.data(), input.size(), limit) ||
        !output || size != declared)
        throw std::runtime_error("LZ decode failed");
    return std::vector<unsigned char>(output, output + size);
}
}

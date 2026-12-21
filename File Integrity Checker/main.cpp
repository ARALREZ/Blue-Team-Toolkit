#include <fstream>
#include <iostream>
#include <string>

#include <openssl/evp.h>

namespace {

// Read the file in chunks of 64 KB instead of loading it all into memory.
constexpr std::streamsize kChunkSize = 64 * 1024;

// Computes the SHA-256 of a file using the OpenSSL EVP API.
// Returns false and sets a message on failure; writes the lowercase
// hexadecimal digest to `hexOut` on success.
bool computeSHA256(const std::string& path, std::string& hexOut) {
    std::ifstream file(path, std::ios::binary);
    if (!file.is_open()) {
        std::cerr << "Error: Unable to open file: " << path << std::endl;
        return false;
    }

    EVP_MD_CTX* ctx = EVP_MD_CTX_new();
    if (ctx == nullptr) {
        std::cerr << "Error: Failed to create OpenSSL hash context." << std::endl;
        return false;
    }

    unsigned char digest[EVP_MAX_MD_SIZE];
    unsigned int digestLen = 0;

    if (EVP_DigestInit_ex(ctx, EVP_sha256(), nullptr) != 1) {
        EVP_MD_CTX_free(ctx);
        std::cerr << "Error: SHA-256 initialization failed." << std::endl;
        return false;
    }

    char buffer[kChunkSize];
    while (file) {
        file.read(buffer, kChunkSize);
        std::streamsize bytesRead = file.gcount();
        if (bytesRead > 0) {
            if (EVP_DigestUpdate(ctx, buffer, static_cast<size_t>(bytesRead)) != 1) {
                EVP_MD_CTX_free(ctx);
                std::cerr << "Error: SHA-256 update failed." << std::endl;
                return false;
            }
        }
        if (file.eof()) {
            break;
        }
    }

    if (file.bad()) {
        EVP_MD_CTX_free(ctx);
        std::cerr << "Error: Failed to read file: " << path << std::endl;
        return false;
    }

    if (EVP_DigestFinal_ex(ctx, digest, &digestLen) != 1) {
        EVP_MD_CTX_free(ctx);
        std::cerr << "Error: SHA-256 finalization failed." << std::endl;
        return false;
    }
    EVP_MD_CTX_free(ctx);

    static const char hexDigits[] = "0123456789abcdef";
    hexOut.clear();
    hexOut.reserve(digestLen * 2);
    for (unsigned int i = 0; i < digestLen; ++i) {
        hexOut.push_back(hexDigits[digest[i] >> 4]);
        hexOut.push_back(hexDigits[digest[i] & 0x0F]);
    }

    return true;
}

} // namespace

int main(int argc, char* argv[]) {
    if (argc != 2) {
        std::cerr << "Usage: " << argv[0] << " <file_path>" << std::endl;
        return 1;
    }

    const std::string path = argv[1];
    std::string hex;
    if (!computeSHA256(path, hex)) {
        return 1;
    }

    std::cout << "========== FILE INTEGRITY CHECKER ==========" << std::endl;
    std::cout << std::endl;
    std::cout << "File: " << path << std::endl;
    std::cout << std::endl;
    std::cout << "SHA-256:" << std::endl;
    std::cout << hex << std::endl;
    std::cout << std::endl;
    std::cout << "Status: SUCCESS" << std::endl;

    return 0;
}

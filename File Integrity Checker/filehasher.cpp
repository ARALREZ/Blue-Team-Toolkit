#include "filehasher.h"

#include <QByteArray>
#include <QFile>

#include <openssl/evp.h>

namespace {

// Read files in chunks of 64 KB instead of loading the whole file into memory.
constexpr int kChunkSize = 64 * 1024;

} // namespace

bool FileHasher::computeSHA256(const QString& path, QString& hexOut, QString& errorOut) const {
    QFile file(path);
    if (!file.open(QIODevice::ReadOnly)) {
        errorOut = "Unable to open file: " + path;
        return false;
    }

    EVP_MD_CTX* ctx = EVP_MD_CTX_new();
    if (ctx == nullptr) {
        errorOut = "Failed to create OpenSSL hash context.";
        return false;
    }

    unsigned char digest[EVP_MAX_MD_SIZE];
    unsigned int digestLen = 0;

    if (EVP_DigestInit_ex(ctx, EVP_sha256(), nullptr) != 1) {
        EVP_MD_CTX_free(ctx);
        errorOut = "SHA-256 initialization failed.";
        return false;
    }

    QByteArray buffer = file.read(kChunkSize);
    qint64 bytesRead = buffer.size();
    while (bytesRead > 0) {
        if (EVP_DigestUpdate(ctx, buffer.constData(), static_cast<size_t>(bytesRead)) != 1) {
            EVP_MD_CTX_free(ctx);
            errorOut = "SHA-256 update failed.";
            return false;
        }
        // Read the next chunk; an empty buffer means the end of the file was reached.
        buffer = file.read(kChunkSize);
        bytesRead = buffer.size();
    }

    if (file.error()) {
        EVP_MD_CTX_free(ctx);
        errorOut = "Failed to read file: " + path;
        return false;
    }

    if (EVP_DigestFinal_ex(ctx, digest, &digestLen) != 1) {
        EVP_MD_CTX_free(ctx);
        errorOut = "SHA-256 finalization failed.";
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

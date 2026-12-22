#ifndef FILEHASHER_H
#define FILEHASHER_H

#include <QString>

// Computes SHA-256 hashes for files using the OpenSSL EVP API.
class FileHasher {
public:
    // Computes the SHA-256 of the file located at `path`.
    // On success, returns true and fills `hexOut` with the 64-character
    // lowercase hexadecimal digest of the file.
    // On failure, returns false and fills `errorOut` with a readable
    // error message.
    bool computeSHA256(const QString& path, QString& hexOut, QString& errorOut) const;
};

#endif // FILEHASHER_H

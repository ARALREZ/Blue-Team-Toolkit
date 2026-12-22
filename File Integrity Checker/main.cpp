#include <QApplication>
#include <QFileDialog>
#include <QMessageBox>
#include <QLineEdit>
#include <QLabel>
#include <QPushButton>
#include <QMainWindow>
#include <QWidget>
#include <QVBoxLayout>
#include <QHBoxLayout>

#include <fstream>
#include <string>

#include <openssl/evp.h>

namespace {

// Read the file in chunks of 64 KB instead of loading it all into memory.
constexpr std::streamsize kChunkSize = 64 * 1024;

// Computes the SHA-256 of a file using the OpenSSL EVP API.
// Returns false and fills `errorOut` on failure; writes the lowercase
// hexadecimal digest to `hexOut` on success.
bool computeSHA256(const std::string& path, std::string& hexOut, std::string& errorOut) {
    std::ifstream file(path, std::ios::binary);
    if (!file.is_open()) {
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

    char buffer[kChunkSize];
    while (file) {
        file.read(buffer, kChunkSize);
        std::streamsize bytesRead = file.gcount();
        if (bytesRead > 0) {
            if (EVP_DigestUpdate(ctx, buffer, static_cast<size_t>(bytesRead)) != 1) {
                EVP_MD_CTX_free(ctx);
                errorOut = "SHA-256 update failed.";
                return false;
            }
        }
        if (file.eof()) {
            break;
        }
    }

    if (file.bad()) {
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

} // namespace

class MainWindow : public QMainWindow {
    Q_OBJECT

public:
    explicit MainWindow(QWidget* parent = nullptr);

private slots:
    void onBrowseClicked();
    void onCalculateClicked();
    void onClearClicked();

private:
    void setupUi();
    void setStatusText(const QString& text);

    QLineEdit* m_pathEdit;
    QPushButton* m_browseButton;
    QPushButton* m_calculateButton;
    QPushButton* m_clearButton;
    QLineEdit* m_hashEdit;
    QLabel* m_statusLabel;
};

MainWindow::MainWindow(QWidget* parent) : QMainWindow(parent) {
    setupUi();
}

void MainWindow::setupUi() {
    QWidget* central = new QWidget(this);
    QVBoxLayout* mainLayout = new QVBoxLayout(central);

    QLabel* titleLabel = new QLabel("File Integrity Checker");
    titleLabel->setStyleSheet("font-size: 24px; font-weight: bold;");
    QLabel* versionLabel = new QLabel("v0.1");
    versionLabel->setStyleSheet("font-size: 14px;");

    QLabel* fileSectionLabel = new QLabel("File Selection");
    fileSectionLabel->setStyleSheet("font-weight: bold;");

    m_pathEdit = new QLineEdit(this);
    m_pathEdit->setReadOnly(true);
    m_pathEdit->setPlaceholderText("No file selected");

    QHBoxLayout* pathLayout = new QHBoxLayout;
    pathLayout->addWidget(m_pathEdit);
    m_browseButton = new QPushButton("Browse...");
    pathLayout->addWidget(m_browseButton);

    QHBoxLayout* buttonLayout = new QHBoxLayout;
    m_calculateButton = new QPushButton("Calculate SHA-256");
    m_clearButton = new QPushButton("Clear");
    buttonLayout->addWidget(m_calculateButton);
    buttonLayout->addWidget(m_clearButton);

    QLabel* resultSectionLabel = new QLabel("SHA-256 Result");
    resultSectionLabel->setStyleSheet("font-weight: bold;");

    m_hashEdit = new QLineEdit(this);
    m_hashEdit->setReadOnly(true);
    m_hashEdit->setStyleSheet("font-family: monospace; font-size: 14px;");

    m_statusLabel = new QLabel("Status: Ready");

    mainLayout->addWidget(titleLabel);
    mainLayout->addWidget(versionLabel);
    mainLayout->addWidget(fileSectionLabel);
    mainLayout->addLayout(pathLayout);
    mainLayout->addLayout(buttonLayout);
    mainLayout->addWidget(resultSectionLabel);
    mainLayout->addWidget(m_hashEdit);
    mainLayout->addWidget(m_statusLabel);
    mainLayout->addStretch();

    setCentralWidget(central);

    connect(m_browseButton, &QPushButton::clicked, this, &MainWindow::onBrowseClicked);
    connect(m_calculateButton, &QPushButton::clicked, this, &MainWindow::onCalculateClicked);
    connect(m_clearButton, &QPushButton::clicked, this, &MainWindow::onClearClicked);
}

void MainWindow::setStatusText(const QString& text) {
    m_statusLabel->setText(text);
}

void MainWindow::onBrowseClicked() {
    const QString fileName = QFileDialog::getOpenFileName(this, "Select File to Check", "", "All Files (*)");
    if (fileName.isEmpty()) {
        // User cancelled the dialog; return to the initial state.
        setStatusText("Status: Ready");
        return;
    }
    m_pathEdit->setText(fileName);
    setStatusText("Status: Ready");
}

void MainWindow::onCalculateClicked() {
    const QString path = m_pathEdit->text();
    if (path.isEmpty()) {
        setStatusText("Status: ERROR");
        QMessageBox::warning(this, "File Integrity Checker", "No file selected. Please browse and select a file.");
        return;
    }

    setStatusText("Status: Calculating...");
    std::string hex;
    std::string error;
    if (!computeSHA256(path.toStdString(), hex, error)) {
        m_hashEdit->clear();
        setStatusText("Status: ERROR");
        QMessageBox::critical(this, "File Integrity Checker", QString::fromStdString(error));
        return;
    }

    m_hashEdit->setText(QString::fromStdString(hex));
    setStatusText("Status: SUCCESS");
}

void MainWindow::onClearClicked() {
    m_pathEdit->clear();
    m_hashEdit->clear();
    setStatusText("Status: Ready");
}

int main(int argc, char* argv[]) {
    QApplication app(argc, argv);
    MainWindow window;
    window.show();
    return app.exec();
}

#include "main.moc"

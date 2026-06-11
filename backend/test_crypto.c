#include <openssl/evp.h>
#include <openssl/rsa.h>
#include <openssl/ec.h>
#include <openssl/pem.h>

int main() {

    OpenSSL_add_all_algorithms();

    EVP_CIPHER *cipher =
        (EVP_CIPHER *)EVP_aes_256_gcm();

    RSA *rsa = RSA_new();

    EC_KEY *ec =
        EC_KEY_new_by_curve_name(
            NID_X9_62_prime256v1
        );

    return 0;
}

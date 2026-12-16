// Copilot loads the OS libraries by soname, independently of the openssl CLI.
#include <dlfcn.h>
#include <stdio.h>

int main(void) {
    const char *libraries[] = {"libcrypto.so.3", "libssl.so.3"};
    for (size_t i = 0; i < sizeof libraries / sizeof libraries[0]; ++i) {
        if (!dlopen(libraries[i], RTLD_NOW | RTLD_LOCAL)) {
            fprintf(stderr, "OpenSSL 3 runtime unavailable: %s\n", dlerror());
            return 1;
        }
    }
    return 0;
}

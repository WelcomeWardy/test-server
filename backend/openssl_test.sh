#!/bin/bash

openssl version

openssl ciphers -v

openssl rsa \
-in certs/rsa_private.pem \
-check

openssl ec \
-in certs/ecc_private.pem \
-check

openssl x509 \
-in certs/server.crt \
-text \
-noout

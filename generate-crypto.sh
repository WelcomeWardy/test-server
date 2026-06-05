#!/bin/bash

mkdir -p backend/certs
mkdir -p backend/secrets
mkdir -p backend/database
mkdir -p nginx/ssl

openssl req -x509 -newkey rsa:4096 \
-keyout nginx/ssl/privkey.pem \
-out nginx/ssl/fullchain.pem \
-days 365 \
-nodes \
-subj "/CN=localhost"

openssl genrsa \
-out backend/certs/rsa_private.pem \
2048

openssl rsa \
-in backend/certs/rsa_private.pem \
-pubout \
-out backend/certs/rsa_public.pem

openssl ecparam \
-name prime256v1 \
-genkey \
-noout \
-out backend/certs/ecc_private.pem

openssl ec \
-in backend/certs/ecc_private.pem \
-pubout \
-out backend/certs/ecc_public.pem

openssl rand 32 \
> backend/secrets/aes.key

openssl rand -hex 32 \
> backend/secrets/jwt.secret

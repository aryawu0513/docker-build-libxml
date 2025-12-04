#!/bin/bash

set -eu

IMAGE=build-libxml2
podman build . -t $IMAGE --build-arg uid=$UID

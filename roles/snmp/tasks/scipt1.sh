#!/bin/bash

FILE=/home/ubuntu/.ssh/authorized_keys
if test -f "$FILE"; then
    echo "$FILE exists, deleting..."
    rm /home/ubuntu/.ssh/authorized_keys
fi

#!/bin/bash

echo "Test Ansible Ping for all nodes"
ansible leaf:spine:exit -m ping
ansible server0* -m ping


#!/usr/bin/env python

import gitlab
import os

TOKEN = os.getenv('API_TOKEN')
URL = "https://gitlab.com"

for runner in gitlab.Gitlab(URL, private_token=TOKEN).runners.list(all=True):
    try:
        if runner.attributes['status'] == "not_connected":
            print("Removing not connected/inactive runner:")
            print(runner)
            runner.delete()
    # e.g. when runner is associated with multiple projects 
    except Exception as ex:
        print(ex)

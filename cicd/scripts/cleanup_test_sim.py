#!/usr/bin/env python

import json
import sys
import os
from air_sdk import AirApi

if "staging" in os.getenv('CI_COMMIT_REF_NAME'):
    air = AirApi(api_url='https://staging.air.cumulusnetworks.com/api/', api_version='v1')
else:
    air = AirApi()

air.authorize(username=os.getenv('AIR_USERNAME'), password=os.getenv('AIR_PASSWORD'))

########## Delete the sim we cloned for test
# pull back in simulation PUT response from earlier job for details
simulation_response = {}
with open('simulation_duplicate_response.json') as json_file:
    simulation_response = json.load(json_file)

tested_simulation = air.simulation.get_simulation(simulation_response["id"])

# Uncomment if we want to unconditionally dispose of the test sim
#tested_simulation.delete()

# Uncomment if we want to store and power off the test simulation
#tested_simulation.store()

print("")
print("")
print("Simulation Passed:")
print("")
print("Simulation Owner: " + tested_simulation.name)
#print("Simulation Title: " + tested_simulation.name)
print("Simulation API URL: " + tested_simulation.url)
print("Simulation ID: " + tested_simulation.id)
print("NetQ Username: " + tested_simulation.netq_username)
print("NetQ Password: " + tested_simulation.netq_password)
print("NetQ URL: https://air.netq.cumulusnetworks.com")
print("AIR UI Simulation Access URL: " + https://air.cumulusnetworks.com/ + tested_simulation.id + "/Simulation")
print("")

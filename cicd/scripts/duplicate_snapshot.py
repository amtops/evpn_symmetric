#!/usr/bin/env python

import os
import json
import sys
import re
from air_sdk import AirApi
from datetime import datetime, timedelta

# argv[0],[1],[2] is len of 3
if len(sys.argv) == 3:
    SITE = sys.argv[1]
    PARENT_PIPELINE_ID = sys.argv[2]
else:
    print("Arg error. Abort")
    sys.exit(1)

#check branch name to init sdk
if "staging" in os.getenv('CI_COMMIT_REF_NAME'):
    air = AirApi(api_url='https://staging.air.cumulusnetworks.com/api/', api_version='v1')
else:
    air = AirApi()
 
# function for validating an email for permissions
def check(email):
    regex = '^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'  
    if(re.search(regex,email)):  
        return True    
    else:  
        return False

# auth
air.authorize(username=os.getenv('AIR_USERNAME'), password=os.getenv('AIR_PASSWORD'))

# Get the current CITC simulation & output for report
citc_simulation = air.simulation.get_citc_simulation()
print (citc_simulation.__dict__)

#clone that simulation
cloned_simulation_response = air.simulation.duplicate(citc_simulation.id)
print("Raw response obj dump:")
print(cloned_simulation_response)
print("")

# pull out the simulation obj from the tuple response we get
cloned_simulation = cloned_simulation_response[0]

#store elements of the duplicated simulation that I care about for later CI jobs. Only the ID for now.
simulation_duplicate_response = {}
simulation_duplicate_response["id"] = cloned_simulation.id
print("Duplicated sim id:")
print(json.dumps(simulation_duplicate_response, indent=4))
print("Writing to file...")
with open('simulation_duplicate_response.json', 'w') as outfile:
    json.dump(simulation_duplicate_response, outfile)

### Next update/set cloned sim details
# calculate sleep/expires timers for CI run
now_time = datetime.now()
expires_at = now_time + timedelta(hours=12)
sleep_at = now_time + timedelta(hours=4)

# build the json body to update the details of the freshly duplicated simulation
simulation_update_data = {}
# this name needs to be unique from other simulations for proper netq functionality
simulation_update_data["name"] = SITE + ":" + PARENT_PIPELINE_ID
simulation_update_data["title"] = "PRA CI Simulation"
simulation_update_data["expires_at"] = expires_at.isoformat()
simulation_update_data["sleep"] = "false"
#simulation_patch_data["sleep_at"] = sleep_at.isoformat()

sim_name = SITE + ":" + PARENT_PIPELINE_ID
cloned_sim_update_response = cloned_simulation.update(name=sim_name, title="PRA CI Simulation", expires_at=expires_at.isoformat(), sleep="false")

print("Raw response obj dump:")
print(cloned_sim_update_response)
print("")

# Enable permissions/visibility on AIR by email address:
with open('cicd/email-permissions.txt') as f:
    emails = f.read().splitlines()

#print (emails)
for email in emails:
    if check(email):
        print ("Enabling permission for: " + email)
        air.permission.create_permission(email, simulation=cloned_simulation.id)
    else:
        print ("invalid email address detected: " + email)
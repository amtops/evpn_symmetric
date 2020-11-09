#!/usr/bin/env python

import json
import sys
import os
import requests
from air_sdk import AirApi
from jinja2 import Environment, FileSystemLoader

# set SITE var from args. Bail if not passed in.
if len(sys.argv) > 2:
    SITE = sys.argv[1]
    PARENT_PIPELINE_ID = sys.argv[2]
else:
    print("Arg error. Abort")
    sys.exit(1)

if "staging" in os.getenv('CI_COMMIT_REF_NAME'):
    air = AirApi(api_url='https://staging.air.cumulusnetworks.com/api/', api_version='v1')
else:
    air = AirApi()

air.authorize(username=os.getenv('AIR_USERNAME'), password=os.getenv('AIR_PASSWORD'))

# Build the HTTP HEADERS with an auth token.
# can go away when sdk supports topology
HEADERS = {}
HEADERS["Authorization"] = "Bearer " + air.get_token(username=os.getenv('AIR_USERNAME'), password=os.getenv('AIR_PASSWORD'))

################
# pull in the artifact that stored the simulaion id of our fresh cloned sim
simulation_duplicate_response = {}
with open('simulation_duplicate_response.json') as json_file:
    simulation_duplicate_response = json.load(json_file)

#fetch simulation-nodes for our fresh sim by name
netq_ts_node_json = air.simulation_node.get_simulation_nodes(simulation=simulation_duplicate_response["id"], name="netq-ts")[0]
oob_mgmt_server_node_json = air.simulation_node.get_simulation_nodes(simulation=simulation_duplicate_response["id"], name="oob-mgmt-server")[0]

#load template
file_loader = FileSystemLoader('cicd/templates')
env = Environment(loader=file_loader)
template = env.get_template('runner-reg-instructions.sh.j2')

#build oob-mgmt-server instructions
data = {}
data["/home/cumulus/runner-script.sh"] = template.render(site=SITE, parent_pipeline_id=PARENT_PIPELINE_ID, simulation_node_name="oob-mgmt-server", ci_server_url=os.getenv('CI_SERVER_URL'), runner_reg_token=os.getenv('RUNNER_REG_TOKEN'))
data["post_cmd"] = ["sh /home/cumulus/runner-script.sh"]

oob_mgmt_instructions_post_data = {}
oob_mgmt_instructions_post_data["executor"] = "file"
oob_mgmt_instructions_post_data["data"] = json.dumps(data)

oob_mgmt_instructions_url = oob_mgmt_server_node_json["url"] + "instructions/"

########
print("About to send instructions to oob-mgmt-server:")
print(json.dumps(oob_mgmt_instructions_post_data, indent=4))
try:
    oob_mgmt_instructions_response = requests.post(url=oob_mgmt_instructions_url, headers=HEADERS, json=oob_mgmt_instructions_post_data)
    oob_mgmt_instructions_response.raise_for_status()
    oob_mgmt_instructions_response = oob_mgmt_instructions_response.json()
except requests.exceptions.HTTPError as err:
    print("HTTP Error submitting the clone instructions!")
    print(err)
    sys.exit(1)
 
print("oob_mgmt Instructions post response:")
print(json.dumps(oob_mgmt_instructions_response, indent=4))
print("Writing to file...")
with open('oob_mgmt_instructions_response.json', 'w') as outfile:
    json.dump(oob_mgmt_instructions_response, outfile)

####### Work on netq-ts
#build netq-ts instructions
data = {}
data["/home/cumulus/runner-script.sh"] = template.render(site=SITE, parent_pipeline_id=PARENT_PIPELINE_ID, simulation_node_name="netq-ts", ci_server_url=os.getenv('CI_SERVER_URL'), runner_reg_token=os.getenv('RUNNER_REG_TOKEN'))
data["post_cmd"] = ["sh /home/cumulus/runner-script.sh"]

netq_ts_instructions_post_data = {}
netq_ts_instructions_post_data["executor"] = "file"
netq_ts_instructions_post_data["data"] = json.dumps(data)

netq_ts_instructions_url = netq_ts_node_json["url"] + "instructions/"
#####
print("About to send instructions to netq-ts:")
print(json.dumps(netq_ts_instructions_post_data, indent=4))
try:
    netq_ts_instructions_response = requests.post(url=netq_ts_instructions_url, headers=HEADERS, json=netq_ts_instructions_post_data)
    netq_ts_instructions_response.raise_for_status()
    netq_ts_instructions_response = netq_ts_instructions_response.json()
except requests.exceptions.HTTPError as err:
    print("HTTP Error submitting the clone instructions!")
    print(err)
    sys.exit(1)

print("NetQ-TS Instruction post response:")
print(json.dumps(netq_ts_instructions_response, indent=4))
print("Writing to file...")
# write to file
with open('netq_ts_instructions_response.json', 'w') as outfile:
    json.dump(netq_ts_instructions_response, outfile)

print ("Done")

#!/usr/bin/env python3
"""
:)

"""
import os
from air_sdk import AirApi
#from helpers import *

if __name__ == '__main__':
    env_username = os.getenv('username')
    env_user_token = os.getenv('user_token')
    env_sim_id = os.getenv('sim_id')

    print ("Trying to connect air environment")
    AIR = AirApi(api_url='https://air.nvidia.com/api/', username=env_username, password=env_user_token)

    SIMULATION = AIR.simulations.get(env_sim_id)

    # call action to store the simulation
    RESPONSE = SIMULATION.control(action='store')

    # get job by id
    STORE_JOB = AIR.jobs.get(RESPONSE["jobs"][0])

    print("Simulation Storing. Waiting for store to complete")

#    wait_for_job(STORE_JOB)

    print("Simulation Stored.")

    
    
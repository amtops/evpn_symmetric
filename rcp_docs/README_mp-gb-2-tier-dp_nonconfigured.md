<!-- AIR:tour -->

# Spectrum™-X v2.1 GB Configuration using Reference Configuration Playbook (RCP)

This demo environment includes a non-provisioned Spectrum™-X 2.1 GB 2-tier dual-plane compute network (East-West) topology following the [Spectrum™-X 2.1.0 Reference Architecture for B/GB300 Systems with CX-8 SuperNICs](https://apps.nvidia.com/PID/ContentLibraries/Detail/1151337). In this guide, you will go through a step-by-step process for configuring the East-West network using the [Reference Configuration Playbook v2.1 - spectrum-x-rcp-V2.1.0-GA2.tar](https://apps.nvidia.com/pid/contentlibraries/detail?id=1151215) (RCP) tool.

Check out the [Spectrum™-X v2.1: Preconfigured GB 2-Tier Dual Plane Topology](https://ngc.air-inside.nvidia.com/demos?demo=82fee2fb-3b45-443f-9d7f-163f82a9dd13) demo in Air Marketplace to view the applied East-West network configuration.

## RCP Overview

RCP is a Day 0 cluster E-W network bring-up tool. It is built in Python and uses Ansible, NVUE Ansible Modules, and templating to automate end-to-end network fabric configuration following the Spectrum™-X Reference Architecture and [NVIDIA Spectrum-X Fabric Optimized for AI Cloud - Deployment Guide v2.1.3](https://apps.nvidia.com/pid/contentlibraries/detail?id=1155261). 

It is packaged within a Docker container and includes all the scripts, Cumulus Linux switch configuration logic, and required host packages (DOCA, FW, and SPC-X CC) to set up the compute fabric A-Z. It provides a reference configuration for pure routed (L3) and multi-tenant clusters running routed EVPN (L3EVPN). 

In addition to the network configuration, RCP provides topology, configuration, and connectivity validation capabilities. All those are available using the RCP-Tool Command Line Interface (CLI).

As this demo runs on Air, only the SN5600 Spectrum™-4 switches running [Cumulus VX](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-vx/) 5.16.1 will be provisioned with full Spectrum™-X configuration. The GB nodes are simulated using standard Ubuntu 22.04.2 servers with regular NICs rather than ConnectX-8 SuperNICs. They are configured only with IP and routing configuration for compute network connectivity testing. No host packages are installed by RCP.

<!-- AIR:page -->

## Demo Topology Overview

This Spectrum™-X cluster topology is comprised of 2 scalable units (SU) with two nodes from a single GB rack. Every GPU (rail) on a GB tray is one hop away from the respective GPUs (rail) on the other GB tray within a given SU.
Each of the four rails in the SU connects to a dedicated leaf switch in both planes. The two planes are identical Clos fabrics, forming a dual-plane cluster architecture. Within each plane, all SUs connect through a spine layer that enables intra- and inter-rail communication and provides mesh connectivity to all leaf switches. Both planes include an equal number of switches.

![Demo Topology](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/mp-gb-2-tier-dp_nonconfigured_topology.png?ref_type=heads)

**Note:** Sometimes the devices may be ordered differently on the canvas, drag them to reorder.

Device names are as follows:

- Leaf: leaf-p`<plane-id>`-su`<su-id>`-r`<rail-group-id>`
- Spine: spine-p`<plane-id>`-s`<spine-id>`
- GB: gb-su`<su-id>`-r`<rail-id>`-h`<host-id>`

Each plane contains 4 leaf switches per SU (one per rail) and 6 spine switches.

| __SU00__         | __SU01__         | __Spine__    |
| ---------------- | ---------------- | -------------|
| leaf-p0-su00-r0  | leaf-p0-su01-r0  | spine-p0-s00 |
| leaf-p0-su00-r1  | leaf-p0-su01-r1  | spine-p0-s01 |
| leaf-p0-su00-r2  | leaf-p0-su01-r2  | spine-p0-s02 |
| leaf-p0-su00-r3  | leaf-p0-su01-r3  | spine-p0-s03 |
|                  |                  | spine-p0-s04 |
|                  |                  | spine-p0-s05 |
| leaf-p1-su00-r0  | leaf-p1-su01-r0  | spine-p1-s00 |
| leaf-p1-su00-r1  | leaf-p1-su01-r1  | spine-p1-s01 |
| leaf-p1-su00-r2  | leaf-p1-su01-r2  | spine-p1-s02 |
| leaf-p1-su00-r3  | leaf-p1-su01-r3  | spine-p1-s03 |
|                  |                  | spine-p1-s04 |
|                  |                  | spine-p1-s05 |
| gb-su00-r00-h00  | gb-su01-r00-h00  |              |
| gb-su00-r00-h01  | gb-su01-r00-h01  |              |

<!-- AIR:page -->

# Demo Device Access

After the demo is loaded, double click any node to access its console.

![Console](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/oob_srv.png?ref_type=heads)

![Console_2](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/console.png?ref_type=heads)

Use the default access credentials to log in to the `oob-mgmt-server`. You will be prompted to change the password:

- Username: ***ubuntu***
- Password: ***nvidia***

Log in to GB nodes with the following credentials:

- Username: ***ubuntu***
- Password: ***nvidia***

Log in to Cumulus switches with the following credentials:

- Username: ***cumulus***
- Password: ***Cumu1usLinux!***

You can also access any device from the `oob-mgmt-server` with SSH:

```bash
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf-p0-su00-r0
ubuntu@oob-mgmt-server:~$ ssh ubuntu@gb-su00-r00-h00
```
## SSH Access

Alternatively, you can SSH into the `oob-mgmt-server` from your local machine instead of using the integrated web console. This allows you to utilize your own SSH client of choice, such as PuTTY, and enables other advantages. 

Click **Services > Services List** to view the SSH service information.

![SSH Service](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/ssh_service.png?ref_type=heads)

If your browser allows, click on the service to automatically open the service with an associated app. You can also use the information to manually SSH into the service from your SSH client.  

***Note:*** *The external host and port may change each time you spin up a new demo or start a **stored** simulation.* 

***Note:*** *On this AIR image, interactive SSH from the `oob-mgmt-server` to a switch or host **does require the password** (`Cumu1usLinux!` for `cumulus@…`, `nvidia` for `ubuntu@…`). RCP itself does not prompt you for these — it picks them up automatically from `ansible_ssh_pass` / `ansible_become_pass` in the `inventory/hosts` file.*

```bash
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf-p0-su00-r0
```

View further information and step-by-step instructions in the NVIDIA Air User Guide [here](https://docs.nvidia.com/networking-ethernet-software/nvidia-air/Quick-Start/#services). 

Read about SSH advantages and watch a step-by-step instructional video for enabling SSH in your simulations with PuTTY [here](https://developer.nvidia.com/blog/connect-simulations-with-the-real-world-using-nvidia-air-services).

<!-- AIR:page -->

## RCP Installation

RCP container can be installed and run from any server in the cluster as long as it has Docker installed and has SSH access to all network devices (switches and hosts). In Air simulations, we always use the `oob-mgmt-server` to install the RCP.

Install Docker on the `oob-mgmt-server`, and check that it is running:

```bash
ubuntu@oob-mgmt-server:~$ sudo apt-get update && sudo DEBIAN_FRONTEND=noninteractive apt-get install -y docker.io
```

```bash
ubuntu@oob-mgmt-server:~$ sudo docker --version
Docker version <version>, build <build>     # example: 29.1.3 on the current AIR oob image
```
```bash
ubuntu@oob-mgmt-server:~$ dpkg -l | grep docker.io
ii  docker.io                            28.2.2-0ubuntu1~22.04.1                 amd64        Linux container runtime
```
```bash
ubuntu@oob-mgmt-server:~$ sudo systemctl status docker
● docker.service - Docker Application Container Engine
     Loaded: loaded (/lib/systemd/system/docker.service; enabled; vendor preset: enabled)
     Active: active (running) since Tue 2025-10-28 12:34:21 UTC; 54s ago
TriggeredBy: ● docker.socket
       Docs: https://docs.docker.com
   Main PID: 3336 (dockerd)
      Tasks: 7
     Memory: 20.4M
        CPU: 193ms
     CGroup: /system.slice/docker.service
             └─3336 /usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock

Oct 28 12:34:21 oob-mgmt-server dockerd[3336]: time="2025-10-28T12:34:21.323365518Z" level=info msg="Loading containers: start."
Oct 28 12:34:21 oob-mgmt-server dockerd[3336]: time="2025-10-28T12:34:21.478664281Z" level=info msg="Loading containers: done."
Oct 28 12:34:21 oob-mgmt-server dockerd[3336]: time="2025-10-28T12:34:21.491059769Z" level=info msg="Docker daemon" commit="28.2.2-0ubuntu1~22.04.1" containerd-snapshotter=false storage-driver=overlay2 version=28.2.2
Oct 28 12:34:21 oob-mgmt-server dockerd[3336]: time="2025-10-28T12:34:21.491297335Z" level=info msg="Initializing buildkit"
Oct 28 12:34:21 oob-mgmt-server dockerd[3336]: time="2025-10-28T12:34:21.495295271Z" level=warning msg="CDI setup error /var/run/cdi: failed to monitor for changes: no such file or directory"
Oct 28 12:34:21 oob-mgmt-server dockerd[3336]: time="2025-10-28T12:34:21.495398926Z" level=warning msg="CDI setup error /etc/cdi: failed to monitor for changes: no such file or directory"
Oct 28 12:34:21 oob-mgmt-server dockerd[3336]: time="2025-10-28T12:34:21.509460543Z" level=info msg="Completed buildkit initialization"
Oct 28 12:34:21 oob-mgmt-server dockerd[3336]: time="2025-10-28T12:34:21.521751193Z" level=info msg="Daemon has completed initialization"
Oct 28 12:34:21 oob-mgmt-server dockerd[3336]: time="2025-10-28T12:34:21.521891884Z" level=info msg="API listen on /run/docker.sock"
Oct 28 12:34:21 oob-mgmt-server systemd[1]: Started Docker Application Container Engine.
```

There are two ways to install the RCP container on the `oob-mgmt-server`:

- Pull it from the NVIDIA internal GitLab-Master directly to the server. This method is the recommended (and faster) for internal NVIDIA users.
- Download it from the Product Information Delivery (PID) portal via this [link](https://apps.nvidia.com/pid/contentlibraries/detail?id=1151215), and upload it to the server. This method is for partners or for non-simulated environments (POC, customers, etc.).

### install the RCP container from NVIDIA's GitLab-master:

1. Login to the GitLab-master using your GitLab account (NVIDIA email) and access token.

```bash
ubuntu@oob-mgmt-server:~$ sudo docker login gitlab-master.nvidia.com:5005 -u <nvidia gitlab account> -p <access token>
```

**Note:** Make sure you have created a [personal access token](https://docs.gitlab.com/ee/user/profile/personal_access_tokens.html#create-a-personal-access-token) with `read_registry` scope. 

2. Create RCP-required folders on the server.

```bash
ubuntu@oob-mgmt-server:~$ mkdir -p ~/spectrum-x-rcp/topology/out ~/spectrum-x-rcp/var/log ~/spectrum-x-rcp/inventory
```

3. Pull and run the RCP V2.1.0-GA2 container with the following parameters.

```bash
ubuntu@oob-mgmt-server:~$ sudo docker run -itd  --network host -v ~/spectrum-x-rcp/config:/root/spectrum-x-rcp/config -v ~/spectrum-x-rcp/inventory:/root/spectrum-x-rcp/inventory:rw -v ~/spectrum-x-rcp/topology/out:/root/spectrum-x-rcp/topology/out:rw -v ~/spectrum-x-rcp/var/log:/var/log:rw -v /etc/hosts:/etc/hosts:ro -v /etc/resolv.conf:/etc/resolv.conf:ro --name spectrum-x-rcp gitlab-master.nvidia.com:5005/cloud-orchestration/spectrum-x-rcp:V2.1.0-GA2
```

4. Check that the container is running on the `oob-mgmt-server`.

```bash
ubuntu@oob-mgmt-server:~$ sudo docker ps
CONTAINER ID   IMAGE                                                                          COMMAND                  CREATED          STATUS          PORTS     NAMES
9237b78ba965   gitlab-master.nvidia.com:5005/cloud-orchestration/spectrum-x-rcp:V2.1.0-GA2   "/root/spectrum-x-rc…"   12 seconds ago   Up 9 seconds             spectrum-x-rcp
```

### install the RCP container from external package (from PID):

1. Download the [container](https://apps.nvidia.com/pid/contentlibraries/detail?id=1151215) tarball locally from PID.
2. Upload the container to the server using SCP, WinSCP, or any other method using the `SSH Service` *external host* and *external port*.
3. Load the RCP Docker image.

```bash
ubuntu@oob-mgmt-server:~$ sudo docker image load < spectrum-x-rcp-V2.1.0-GA2.tar
```

4. Create RCP-required folders on the server.

```bash
ubuntu@oob-mgmt-server:~$ mkdir -p ~/spectrum-x-rcp/topology/out ~/spectrum-x-rcp/var/log ~/spectrum-x-rcp/inventory
```

5. Check the loaded image ID.

```bash
ubuntu@oob-mgmt-server:~$ sudo docker images
```

Example:

```bash
ubuntu@oob-mgmt-server:~$ sudo docker images
REPOSITORY   TAG       IMAGE ID       CREATED      SIZE
<none>       <none>    41a0b0d478f4   8 days ago   1.46GB
```

6. Run the RCP Docker image (use the container's `IMAGE ID`) with the following parameters.

```bash
ubuntu@oob-mgmt-server:~$ sudo docker run -itd  --network host -v ~/spectrum-x-rcp/config:/root/spectrum-x-rcp/config -v ~/spectrum-x-rcp/inventory:/root/spectrum-x-rcp/inventory:rw -v ~/spectrum-x-rcp/topology/out:/root/spectrum-x-rcp/topology/out:rw -v ~/spectrum-x-rcp/var/log:/var/log:rw -v /etc/hosts:/etc/hosts:ro -v /etc/resolv.conf:/etc/resolv.conf:ro --name spectrum-x-rcp <IMAGE ID>
```

7. Check that the container is running on the `oob-mgmt-server` (the `IMAGE` will be as the `IMAGE ID` used in the previous command).

```bash
ubuntu@oob-mgmt-server:~$ sudo docker ps
CONTAINER ID   IMAGE          COMMAND                  CREATED          STATUS          PORTS     NAMES
922a6fd39c5c   41a0b0d478f4   "/root/spectrum-x-rc…"   15 minutes ago   Up 15 minutes             spectrum-x-rcp
```

<!-- AIR:page -->

## RCP Configuration

RCP requires two configuration files to configure the E-W cluster. These files specify the devices, cluster size, topology, and the desired configuration parameters.

- Main configuration file that defines the cluster parameters.
- Inventory file that defines all cluster devices and their access credentials.

Enter the container's bash to start its configuration.

```bash
ubuntu@oob-mgmt-server:~$ sudo docker exec -it spectrum-x-rcp /bin/bash
```

### Main Configuration File

The `config.yaml` file is the main RCP configuration file. It is located in the `config` folder inside the container and defines the cluster scale, topology, and desired configuration parameters.

Edit the `config.yaml` file to match the demo topology. 

**Note:** You can download the prebuilt [`config.yaml`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-2-tier-dp_nonconfigured/config.yaml) directly inside the container:

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp/config # wget https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-2-tier-dp_nonconfigured/config.yaml
```
These configuration elements are mandatory for this demo topology.

- `is_simulation`: `true` # True | False
- `pod_num`: `1`  # 1-32, only relevant to 3-tier topologies, ignored for 2-tier.
- `pod_size`: `2` # 1-64, Number of SUs per POD.
- `topology`: `"2-tier"` # 2-tier | 2-tier-poc | 3-tier
- `system_type`: `"gb"` # h100 | gb | b300
- `nic_type`: `"ConnectX-8"`  # BlueField-3 | ConnectX-7 | ConnectX-8
- `planes_num`: `2` # 1 (for ConnectX-7, BlueField-3) | 2/4 (for ConnectX-8)
- `cx_card_breakout`: `2` # 1 (for ConnectX-7, BlueField-3) | 2/4 (for ConnectX-8)
- `leaf_downlinks_breakout`: `2`
- `switch_breakout`: `2` # leaf-spine and spine-ssp breakout
- `leaf_rails`: `1`

These configuration elements are optional for this demo. You can set different values or leave their defaults.

- `overlay`: `"l3evpn"` # none | l3evpn
- `l3evpn_config`: `{"vrf": "tenant1", "vni": 4001}`
- `ip_version`: `"ipv4"` # ipv4 | ipv6
- `host_first_octet`: `"172"`
- `telemetry_histogram`: `"internal"` # none | internal | netq

The remaining configuration elements are not supported in Air simulations, so they must be left with their default values.

```bash 
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # nano config/config.yaml
```

```bash
# RCP Configuration File
# For RCP user manual, please contact your CPM.

# Cluster Environment
is_simulation: True # true | false

# Cluster Size
pod_num: 1  # 1-32, only relevant to 3-tier topologies, ignored for 2-tier.
pod_size: 2 # 1-64, Number of SUs per POD for non-blocking-ratio. 1-96, with blocking-ratio.

# Cluster Topology Design
topology: "2-tier" # 2-tier | 2-tier-poc | 3-tier
system_type: "gb" # h100 | gb | b300 | b200
hwlb_mode: "none"  # none | multiplane

# NIC Type
nic_type: "ConnectX-8"  # BlueField-3 | ConnectX-7 | ConnectX-8

# K8S environment
is_k8s: false # true or false
k8s_net_operator_version: ""  # Set the expected NetworkOperator version (e.g., v26.1.0)

####################################### Networking configuration parameters #########################################

# Spectrum-XGS (Giga Scale) Configuration
is_long_haul: false  # true | false - Enable long-haul cross-datacenter QoS tuning
long_haul_rtt_threshold: 18000  # RTT threshold (usec) to trigger long-haul CC slot. Default 18000 fits ~2KM distance.

# E-W Mulit-tenancy
overlay: "l3evpn" # none | l3evpn
# Configure 1 Tenant for L3 EVPN
l3evpn_config: { "vrf": "tenant1",
                 "vni": 4001 }

# ip protocol version
ip_version: "ipv4" # ipv4 | ipv6

################################### GB300/B300 only system-type parameters ######################################
# planes_num and cx_card_breakout must be set identical.
# leaf_downlinks_breakout and switch_breakout must be set identical.
planes_num: 2 # 1 for ConnectX-7, BlueField-3 | 2/4 for ConnectX-8
cx_card_breakout: 2 # 1 for ConnectX-7, BlueField-3 | 2/4 for ConnectX-8
leaf_downlinks_breakout: 2 # 2 for ConnectX-7, BlueField-3, ConnectX-8 (dual-plane) | 4 for ConnectX-8 (quad-plane)
switch_breakout: 2 # leaf-spine and spine-ssp breakout, must be identical to leaf_downlinks_breakout
num_of_racks_per_su: 3 # 2/3/7 (2/3 - SWLB, 3/7 - HWPLB)
blocking_ratio: false  # GB 3-tier only: apply 3:1 blocking ratio (spine_downlinks:spine_uplinks)

######################################### Host parameters ##############################################
# List 8 (H100/B200/B300) or 4 (GB) host NICS net devices / pci addresses ordered by GPU0-GPU7 (H100/B200/B300) / GPU0-GPU3 (GB).
# For GPU to NIC mapping, check the server vendor documentation.

# Ports renaming is used by default. Providing ports_rename together with host_interfaces is not allowed.
#
# In GB systems with ConnectX-8 (breakout):
# - ports_rename is mandatory, using host_interfaces will fail.
# - List only the master PCI address of each HCA, e.g. xxxx:xx:xx.0, yyyy:yy:yy.0,...

# Ports renaming - RDMA and netdev names
# Specify pci addresses per each vendor in your cluster (vendor type for each host must be specified in inventory file).
ports_rename:
  rdma_prefix: "roce_"
  netdev_prefix: "eth_"
  pci_addr:
    #dell: ["0000:1a:00.0", "0000:3c:00.0", "0000:4d:00.0", "0000:5e:00.0", "0000:9c:00.0", "0000:bc:00.0", "0000:cc:00.0", "0000:dc:00.0"] 
    GB: ["0002:03:00.0", "0000:03:00.0", "0012:03:00.0", "0010:03:00.0"] 

# Uncomment to use host_interfaces, list the Net device names.
# host_interfaces: ["enp26s0f0np0", "enp60s0f0np0", "enp77s0f0np0", "enp94s0f0np0", "enp156s0f0np0", "enp188s0f0np0", "enp204s0f0np0", "enp220s0f0np0"]

# Host IPv4 address first octet. IPv6 is predefined.
# Defaults: 
#   2-tier - X.16/12
#   3-tier – X/8
# For 2-tier, use host_first_octet "172", for 3-tier, use "10".
host_first_octet: "172"

# Telemetry - host configuration
# Uncomment to use DOCA Telemetry Service (DTS). DTS container must run before running RCP.
# telemetry_dts_config_path: "/opt/mellanox/doca/services/telemetry/config/" # DTS configuration directory.

# Host configuration method
host_configurator: "linux" # linux | dms

# DMS with certificate authorization mode:
# If true, root's ca certificate (ca.crt) and private-key (ca.key) files must be located at config/certs/ folder.
dms_certificate_mode: False # true | false

############################################### Switch parameters ###############################################

# Number of rails connect to leaf - 2 for H100/H200/B200/GB200 and 1 for B300/GB300.
leaf_rails: 1

# Telemetry - switch configuration
telemetry_histogram: "internal" # none | internal | netq

# For OTLP streaming, uncomment telemetry_otlp_destinations. You can add more than one destination
# telemetry_otlp_destinations:
#   -  telemetry_otlp_dest: ""
#      telemetry_otlp_port: 4317
#   -  telemetry_otlp_dest: ""
#      telemetry_otlp_port: 4317

# Configure Cable validater tool (CVT) ACL on switches
cable_validator: True # true | false

# Uncomment section to use switch_rsyslog
#switch_rsyslog: >
#  *.* action( action.resumeRetryCount="-1" queue.filename="Data-Lake-forwarding.queue" queue.maxDiskSpace="9g"
#  queue.maxFileSize="50m" queue.saveOnShutdown="on" queue.timeoutEnqueue="0" queue.type="linkedlist"
#  target="127.0.0.1" port="54526" protocol="udp" device="mgmt"
#  template="RSYSLOG_SyslogProtocol23Format" type="omfwd" )

################################################## Packages #########################################################
# REQUIRED: Set to the exact .deb filename you placed under /doca inside the RCP container.
# Example: "doca-host_3.3.0-046000-26.01-ubuntu2204_amd64.deb"
doca_for_host_pkg: "doca-host_3.3.0-046000-26.01-ubuntu2204_amd64.deb"

# REQUIRED: Set to the exact firmware filename you placed under /doca.
# - For BlueField-3 use a .bfb bundle (e.g. "bf-fwbundle-<ver>.bfb")
# - For ConnectX-7/8 use a .bin file (e.g. "fw-ConnectX7-rel-<ver>.bin")
firmware: ""

# Set the expected Firmware version (Only applicable for validation)
# Example: "32.48.0382"
desired_fw_version: ""

# N/S (Only applicable for BCM)
bfb_image: "bf-bundle-3.3.0-77_26.01_ubuntu-22.04_prod.bfb"
```

The `config.yaml` file contains mandatory and optional parameters; some have defaults that can be changed according to the configured cluster, and some are not used for all topologies. Check out the configuration elements and their meanings in the [RCP v2.1 Documentation](http://pid/1153857).

<!-- AIR:page -->

### Inventory Hosts File

As RCP is based on Ansible, it requires an inventory `hosts` file to define the devices it needs to configure and their access credentials. This file must be specified in the `~/spectrum-x-rcp/inventory/` folder.

**Note:** The RCP `hosts` file must be manually created in addition to the Ansible `hosts` file in the `/etc/ansible/` folder that is automaticaly crested on the `oob-mgmt-server` when the simulation is built in Air.

The inventory file is based on a template and is built in a specific structure. The order of the device groups and hostnames within them is crucial, so make sure to list them sequentially.
Check out the full `hosts` file instructions in the [RCP v2.1 Documentation](http://pid/1153857).

Create the RCP `hosts` file and start filling the device hostnames.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # nano ~/spectrum-x-rcp/inventory/hosts
```
```bash
[host:vars]
ansible_user=ubuntu
ansible_become_pass=nvidia
ansible_ssh_pass=nvidia
type=GB

[switch:vars]
ansible_user=cumulus
ansible_become_pass=Cumu1usLinux!
ansible_ssh_pass=Cumu1usLinux!

[interplane]

[leaf]
leaf-p0-su00-r[0:3]
leaf-p0-su01-r[0:3]
leaf-p1-su00-r[0:3]
leaf-p1-su01-r[0:3]

[spine]
spine-p0-s[00:05]
spine-p1-s[00:05]

[super_spine]

[host]
gb-su00-r[00:02]-h[00:17]
gb-su01-r[00:02]-h[00:17]

[switch:children]
super_spine
spine
leaf

[disabled]
gb-su00-r00-h[02:17]
gb-su00-r[01:02]-h[00:17]
gb-su01-r00-h[02:17]
gb-su01-r[01:02]-h[00:17]
```

**Note:** Change the default devices' access credentials if needed. This demo topology was preconfigured with `ubuntu|nvidia` for hosts and `cumulus|Cumu1usLinux!` for switches.

**Note:** You can download the prebuilt [`hosts`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-2-tier-dp_nonconfigured/hosts) directly inside the container:

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp/inventory # wget https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-2-tier-dp_nonconfigured/hosts
```
<!-- AIR:page -->

## RCP Command Line Interface (CLI)

RCP provides the `rcp-tool` CLI, a wrapper around the Ansible CLI that simplifies the use of RCP. It supports command completion with the `TAB` key and offers built-in command syntax help via the `-h` or `--help` options. 

Check out the full list of the `rcp-tool` commands and their details in the [RCP v2.1 Documentation](http://pid/1153857).

The `rcp-tool` CLI features three core components:

- Topology discovery and validation
- Configuration and information
- Network Validation

### Topology Discovery and Validation

RCP can generate a recommended wiring scheme in DOT format. This connectivity file is based on the cluster size and topology type defined in the `initial_config.yaml`. 

Use the `topology recommended` command to generate the recommended wiring scheme. It will create a `recommended.dot` file containing the connectivity details and place it in the `/root/spectrum-x-rcp` folder within the RCP container.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool topology recommended
```

**Note:** This command also creates a `desired-network.dot` connectivity file in the `/topology/out` folder. This DOT file is based on the recommended topology and is used by RCP as the source of truth for the topology configuration in case no discovery is done later. You should not use this RCP internal file, instead, use the `recommended.dot`.

Check out the recommended topology file.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # ls -l | grep recommended
-rw-r--r-- 1 root   root   35546 Oct 28 14:24 recommended.dot

spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # cat recommended.dot
graph network {
"gb-su00-r00-h00" [ role="host" su="0" ]
.
.
.
.
"leaf-p1-su01-r3":"swp59s1" -- "spine-p1-s05":"swp36s1"
}

spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # ls -l topology/out/
total 52
-rw-r--r-- 1 root root 35546 Oct 28 14:24 desired-network.dot
```

For RCP to configure the cluster, it must discover the devices and their connectivity. The topology discovery process gathers information from all devices listed in the inventory `hosts` file, including LLDP data. It also generates an actual connectivity plan, saved in per-device and overall DOT files.

All GB hosts must be "prepared" before running the discovery process. The host preparation process brings-up their interfaces, enables and configures LLDP (startup script and `portidsubtype ifname`), and installs the needed Spectrum-X packages (DOCA, FW, SPCX-CC).

Run the host preparation process using the `host prepare` command.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool host prepare
```

The topology discovery has two modes, `fast` and `full`. The `full` mode brings up all switch interfaces and collects their LLDP information while the `fast` mode assumes the interfaces are already up, and just collects the LLDP data. If the cluster is fresh and no topology discovery has been made (or if it was modified), always use the `full` mode.

Run the full toplogy discovery using the `discover --mode full` command. 

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool topology discover --mode full
```

After the discovery operation finishes, detailed device-level and entire network connectivity DOT files are created in the `topology/out/` folder.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # ls -l topology/out/
total 136
-rw-r--r-- 1 root root 35756 Oct 28 14:31 config_network.dot
-rw-r--r-- 1 root root 35546 Oct 28 14:24 desired-network.dot
-rw-r--r-- 1 root root  2106 Oct 28 14:31 leaf-p0-su00-r0
-rw-r--r-- 1 root root  2106 Oct 28 14:31 leaf-p0-su00-r1
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p0-su00-r2
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p0-su00-r3
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p0-su01-r0
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p0-su01-r1
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p0-su01-r2
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p0-su01-r3
-rw-r--r-- 1 root root  2106 Oct 28 14:31 leaf-p1-su00-r0
-rw-r--r-- 1 root root  2106 Oct 28 14:31 leaf-p1-su00-r1
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p1-su00-r2
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p1-su00-r3
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p1-su01-r0
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p1-su01-r1
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p1-su01-r2
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p1-su01-r3
```

**Note:** The topology discovery doesn't create DOT files for the spines, as their information is included in the leaf files.

If you want to recreate the topology DOT file due to topology change or any other reason, you can run the discovery command with the `--override` flag. 

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool topology discover --override
```

Without the override flag, the discovery command will create a new DOT file with the `network_<timestamp>.dot` name.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool topology discover
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # ls -l topology/out/
total 208
-rw-r--r-- 1 root root 35756 Oct 28 14:31 config_network.dot
-rw-r--r-- 1 root root 35546 Oct 28 14:24 desired-network.dot
-rw-r--r-- 1 root root  2106 Oct 28 14:31 leaf-p0-su00-r0
-rw-r--r-- 1 root root  2106 Oct 28 14:31 leaf-p0-su00-r1
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p0-su00-r2
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p0-su00-r3
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p0-su01-r0
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p0-su01-r1
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p0-su01-r2
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p0-su01-r3
-rw-r--r-- 1 root root  2106 Oct 28 14:31 leaf-p1-su00-r0
-rw-r--r-- 1 root root  2106 Oct 28 14:31 leaf-p1-su00-r1
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p1-su00-r2
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p1-su00-r3
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p1-su01-r0
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p1-su01-r1
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p1-su01-r2
-rw-r--r-- 1 root root  2142 Oct 28 14:31 leaf-p1-su01-r3
-rw-r--r-- 1 root root 35756 Oct 28 14:33 network_20251028_143310.dot
-rw-r--r-- 1 root root 35756 Oct 28 14:33 network_20251028_143329.dot
```

It is crucial to ensure correct cabling before proceeding with cluster configuration. Use the RCP topology validation feature to verify the network setup before cluster configuration. The validation compares the actual wiring against the recommended network cabling and informs you of any differences.

Run the topology validation using the `topology validate` command.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool topology validate
```

In the case of valid cabling, RCP will inform that the topology is correct.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool topology validate
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
topology is correct :)
```

But, if a difference was discovered, it provides a side-by-side comparison between the desired connectivity to the actual mis-cabled/not connected devices and ports.

Here is an example:

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool topology validate
desired: "leaf-p0-su00-r1:swp42s0"  => "spine-p0-s00:swp10s0", but current: "leaf-p0-su00-r1:swp42s0"  =>  "spine-p0-s00:swp10s1"
desired: "leaf-p0-su00-r1:swp42s1"  => "spine-p0-s00:swp10s1", but current: "leaf-p0-su00-r1:swp42s1"  =>  "spine-p0-s00:swp10s0"
desired: "leaf-p0-su01-r1:swp51s0"  => "spine-p0-s01:swp27s0", but current: "leaf-p0-su01-r1:swp51s0"  =>  "spine-p0-s01:swp27s1"
desired: "leaf-p0-su01-r1:swp51s1"  => "spine-p0-s01:swp27s1", but current: "leaf-p0-su01-r1:swp51s1"  =>  "spine-p0-s01:swp27s0"
...
...
desired: "leaf-p1-su00-r2":"swp43s1" => "spine-p1-s01":"swp19s1", but current: XX
desired: "leaf-p1-su00-r2":"swp44s0" => "spine-p1-s01":"swp20s0", but current: XX
desired: "leaf-p1-su00-r2":"swp48s0" => "spine-p1-s01":"swp24s0", but current: XX
desired: "leaf-p1-su01-r0":"swp44s0" => "spine-p1-s01":"swp36s0", but current: XX
desired: "leaf-p1-su00-r2":"swp54s1" => "spine-p1-s02":"swp22s1", but current: XX
...
...--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
desired links:  544
misconfigured:  54
cluster correctness: 90%
```

While the regular validation compares the actual (discovered) connectivity against the recommended (`recommended.dot`). RCP allows you to validate the topology against a desired network DOT file or even between two topology files.

1. Validate a specific DOT file against the recommended connectivity

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool topology validate --topology-file topology/network-topo.dot
```

2. Validate the discovered (actual) connectivity against a specific DOT file

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool topology validate --desired-file  topology/out/desired-network.dot
```

3. Validate a specific DOT file against a desired DOT file

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool topology validate --topology-file topology/network-topo.dot --desired-file  topology/out/desired-network.dot
```

<!-- AIR:page -->

### Configuration and information

#### Switch Configuration

RCP uses a single command to configure all switches in the cluster based on the Spectrum-X deployment guide and the settings defined in the `config.yaml` file, such as overlay, telemetry or other settings. It sets the following:

- Switch hostname.
- Ports' IP addresses.
- Underlay network routing (policies and BGP) + Overlay (VXLAN-EVPN) if set.
- Spectrum-X capablities (AR, RoCE, and QoS settings).

Run the `switch configure` command to configure all switches in the demo. 

**Note:** By default, the configuration is done on the discovered topology file, but it can be based on a specific connectivity plan using the `--topology-file` flag.  

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool switch configure
```

**Note:** RCP supports two switch configuration modes, `yaml` or `nvue`. By default, the recommended configuration mode is set to `--mode yaml`, but you can change it to NVUE by running `rcp-tool switch configure --mode nvue`. 

Using the `switch configure --generate` command, RCP can generate per-switch configuration YAML files (can be used for backup or even ZTP). The configuration files are stored in the `switch/out/` folder.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool switch configure --generate
```

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # ls -l switch/out/
total 1096
-rw-r--r-- 1 root root 40472 Oct 28 14:35 leaf-p0-su00-r0.yaml
-rw-r--r-- 1 root root 40515 Oct 28 14:35 leaf-p0-su00-r1.yaml
-rw-r--r-- 1 root root 40626 Oct 28 14:35 leaf-p0-su00-r2.yaml
-rw-r--r-- 1 root root 40626 Oct 28 14:35 leaf-p0-su00-r3.yaml
-rw-r--r-- 1 root root 40620 Oct 28 14:35 leaf-p0-su01-r0.yaml
-rw-r--r-- 1 root root 40655 Oct 28 14:35 leaf-p0-su01-r1.yaml
-rw-r--r-- 1 root root 40698 Oct 28 14:35 leaf-p0-su01-r2.yaml
-rw-r--r-- 1 root root 40698 Oct 28 14:35 leaf-p0-su01-r3.yaml
-rw-r--r-- 1 root root 40472 Oct 28 14:35 leaf-p1-su00-r0.yaml
-rw-r--r-- 1 root root 40519 Oct 28 14:35 leaf-p1-su00-r1.yaml
-rw-r--r-- 1 root root 40630 Oct 28 14:35 leaf-p1-su00-r2.yaml
-rw-r--r-- 1 root root 40630 Oct 28 14:35 leaf-p1-su00-r3.yaml
-rw-r--r-- 1 root root 40624 Oct 28 14:35 leaf-p1-su01-r0.yaml
-rw-r--r-- 1 root root 40659 Oct 28 14:35 leaf-p1-su01-r1.yaml
-rw-r--r-- 1 root root 40702 Oct 28 14:35 leaf-p1-su01-r2.yaml
-rw-r--r-- 1 root root 40702 Oct 28 14:35 leaf-p1-su01-r3.yaml
-rw-r--r-- 1 root root 58204 Oct 28 14:35 spine-p0-s00.yaml
-rw-r--r-- 1 root root 58204 Oct 28 14:35 spine-p0-s01.yaml
-rw-r--r-- 1 root root 55257 Oct 28 14:35 spine-p0-s02.yaml
-rw-r--r-- 1 root root 55257 Oct 28 14:35 spine-p0-s03.yaml
-rw-r--r-- 1 root root 55257 Oct 28 14:35 spine-p1-s00.yaml
-rw-r--r-- 1 root root 55257 Oct 28 14:35 spine-p1-s01.yaml
-rw-r--r-- 1 root root 55257 Oct 28 14:35 spine-p1-s02.yaml
-rw-r--r-- 1 root root 55257 Oct 28 14:35 spine-p1-s03.yaml
```

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # cat switch/out/leaf-p0-su00-r0.yaml
```

To reset the switches to their factory default configuration, you can use the `switch clean` command.

**THIS COMMAND WILL RESET ALL YOUR SWITCHES CONFIGURATION – USE WITH CAUTION!**

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool switch clean
```

**Note:** RCP supports the configuration and cleanup of all devices in the fabric using a single command. You can run the `rcp-tool all configure` or `rcp-tool all clean`

#### Host Configuration

RCP uses a single command to configure the networking of all hosts in the cluster based on the Spectrum-X deployment guide (the rest are set during the host preparation process). The hosts' IP addresses are based on the subnet's first octet defined in the `config.yaml` file. It sets the following:

- Netplan configuration file with network interfaces, MTU, IP addresses, and routes.
- RoCE, AR, and DOCA PCC tuning.

Run the `host configure` command to configure all hosts in the demo.

**Note:** By defualt, the configuration is done on the discovered topology file, but it can be based on a specific connectivity plan using the `--topology-file` flag.  

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool host configure
```

Using the `host configure --generate` command, RCP can generate per-host Netplan configuration YAML files and the `host_config_validator` script. The configuration files are stored in the `host/out/` folder.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool host configure --generate
```

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # ls -l host/out/
total 20
-rw-r--r-- 1 root root 1740 Oct 28 14:39 gb-su00-r00-h00.yaml
-rw-r--r-- 1 root root 1740 Oct 28 14:39 gb-su00-r00-h01.yaml
-rw-r--r-- 1 root root 1740 Oct 28 14:39 gb-su01-r00-h00.yaml
-rw-r--r-- 1 root root 1740 Oct 28 14:39 gb-su01-r00-h01.yaml
drwxr-xr-x 2 root root 4096 Oct 28 14:39 host_config_validator
```

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # cat host/out/gb-su00-r00-h00.yaml
```

To reset the hosts to their factory default configuration, including removing all Spectum-X related packages, you can use the `host clean` command.

**NOTE: THIS COMMAND WILL RESET ALL YOUR HOSTS CONFIGURATION – USE WITH CAUTION!**

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool host clean
```

**Note:** RCP supports the configuration and cleanup of all devices in the fabric using a single command. You can run the `rcp-tool all configure` or `rcp-tool all clean`

#### Configuration Information

RCP provides switches and hosts essential configuration information for more effective troubleshooting and deployment verification using the `switch show` and `host show` commands.

Check out all swtiches' loopback addresses and their BGP ASN information using the `show --brief` command.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool switch show --brief
+-----------------+---------------+------------+
| switch          | loopback ip   | ASN        |
+-----------------+---------------+------------+
| leaf-p0-su00-r0 | 10.253.128.1  | 4200000000 |
| leaf-p0-su00-r1 | 10.253.128.2  | 4200000001 |
| leaf-p0-su00-r2 | 10.253.128.3  | 4200000002 |
| leaf-p0-su00-r3 | 10.253.128.4  | 4200000003 |
| leaf-p0-su01-r0 | 10.253.128.5  | 4200000004 |
| leaf-p0-su01-r1 | 10.253.128.6  | 4200000005 |
| leaf-p0-su01-r2 | 10.253.128.7  | 4200000006 |
| leaf-p0-su01-r3 | 10.253.128.8  | 4200000007 |
| leaf-p1-su00-r0 | 10.253.128.9  | 4200000000 |
| leaf-p1-su00-r1 | 10.253.128.10 | 4200000001 |
| leaf-p1-su00-r2 | 10.253.128.11 | 4200000002 |
| leaf-p1-su00-r3 | 10.253.128.12 | 4200000003 |
| leaf-p1-su01-r0 | 10.253.128.13 | 4200000004 |
| leaf-p1-su01-r1 | 10.253.128.14 | 4200000005 |
| leaf-p1-su01-r2 | 10.253.128.15 | 4200000006 |
| leaf-p1-su01-r3 | 10.253.128.16 | 4200000007 |
| spine-p0-s00    | 10.253.128.17 | 4201000000 |
| spine-p0-s01    | 10.253.128.18 | 4201000000 |
| spine-p0-s02    | 10.253.128.19 | 4201000000 |
| spine-p0-s03    | 10.253.128.20 | 4201000000 |
| spine-p0-s04    | 10.253.128.21 | 4201000000 |
| spine-p0-s05    | 10.253.128.22 | 4201000000 |
| spine-p1-s00    | 10.253.128.23 | 4201000000 |
| spine-p1-s01    | 10.253.128.24 | 4201000000 |
| spine-p1-s02    | 10.253.128.25 | 4201000000 |
| spine-p1-s03    | 10.253.128.26 | 4201000000 |
| spine-p1-s04    | 10.253.128.27 | 4201000000 |
| spine-p1-s05    | 10.253.128.28 | 4201000000 |
+-----------------+---------------+------------+
```

Check out all switches' and hosts ports, peer ports and the p2p IP addressing using the `show --ports` command (partial output shown for easier review).

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool switch show --ports
+-----------------+---------+--------------+--------------------+-----------+-----------------+
| switch          | port    | ip address   | peer               | peer port | peer ip address |
+-----------------+---------+--------------+--------------------+-----------+-----------------+
| leaf-p0-su00-r0 | swp1s0  | 172.16.0.1   | gb-su00-r00-h00 | eth_p0_r0 | 172.16.0.0      |
| leaf-p0-su00-r0 | swp1s1  | 172.16.0.3   | gb-su00-r00-h01 | eth_p0_r0 | 172.16.0.2      |
| leaf-p0-su00-r0 | swp33s0 | 10.254.0.0   | spine-p0-s00       | swp1s0    | 10.254.0.1      |
| leaf-p0-su00-r0 | swp33s1 | 10.254.0.2   | spine-p0-s00       | swp1s1    | 10.254.0.3      |
| leaf-p0-su00-r0 | swp34s0 | 10.254.0.4   | spine-p0-s00       | swp2s0    | 10.254.0.5      |
| leaf-p0-su00-r0 | swp34s1 | 10.254.0.6   | spine-p0-s00       | swp2s1    | 10.254.0.7      |
| leaf-p0-su00-r0 | swp35s0 | 10.254.0.8   | spine-p0-s00       | swp3s0    | 10.254.0.9      |
| leaf-p0-su00-r0 | swp35s1 | 10.254.0.10  | spine-p0-s00       | swp3s1    | 10.254.0.11     |
| ...             | ...     | ...          | ...                | ...       | ...             |
| ...             | ...     | ...          | ...                | ...       | ...             |
| leaf-p0-su00-r1 | swp1s0  | 172.16.64.1  | gb-su00-r00-h00 | eth_p0_r1 | 172.16.64.0     |
| leaf-p0-su00-r1 | swp1s1  | 172.16.64.3  | gb-su00-r00-h01 | eth_p0_r1 | 172.16.64.2     |
| leaf-p0-su00-r1 | swp33s0 | 10.254.0.18  | spine-p0-s00       | swp5s1    | 10.254.0.19     |
| leaf-p0-su00-r1 | swp33s1 | 10.254.0.20  | spine-p0-s00       | swp6s0    | 10.254.0.21     |
| leaf-p0-su00-r1 | swp34s0 | 10.254.0.22  | spine-p0-s00       | swp6s1    | 10.254.0.23     |
| leaf-p0-su00-r1 | swp34s1 | 10.254.0.24  | spine-p0-s00       | swp7s0    | 10.254.0.25     |
| ...             | ...     | ...          | ...                | ...       | ...             |
| ...             | ...     | ...          | ...                | ...       | ...             |
| leaf-p0-su00-r1 | swp50s0 | 10.254.3.32  | spine-p0-s03       | swp9s0    | 10.254.3.33     |
| leaf-p0-su00-r1 | swp50s1 | 10.254.3.34  | spine-p0-s03       | swp9s1    | 10.254.3.35     |
| leaf-p0-su00-r2 | swp1s0  | 172.16.128.1 | gb-su00-r00-h00 | eth_p0_r2 | 172.16.128.0    |
| leaf-p0-su00-r2 | swp1s1  | 172.16.128.3 | gb-su00-r00-h01 | eth_p0_r2 | 172.16.128.2    |
| leaf-p0-su00-r2 | swp33s0 | 10.254.0.36  | spine-p0-s00       | swp10s0   | 10.254.0.37     |
| ...             | ...     | ...          | ...                | ...       | ...             |
| ...             | ...     | ...          | ...                | ...       | ...             |
| spine-p1-s03    | swp35s0 | 10.254.3.137 | leaf-p1-su01-r3    | swp49s0   | 10.254.3.136    |
| spine-p1-s03    | swp35s1 | 10.254.3.139 | leaf-p1-su01-r3    | swp49s1   | 10.254.3.138    |
| spine-p1-s03    | swp36s0 | 10.254.3.141 | leaf-p1-su01-r3    | swp50s0   | 10.254.3.140    |
| spine-p1-s03    | swp36s1 | 10.254.3.143 | leaf-p1-su01-r3    | swp50s1   | 10.254.3.142    |
+-----------------+---------+--------------+--------------------+-----------+-----------------+
```
```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool host show --ports
+--------------------+-----------+--------------+-----------------+-----------+-----------------+-------------------+
| host               | port      | ip address   | peer            | peer port | peer ip address | traffic_direction |
+--------------------+-----------+--------------+-----------------+-----------+-----------------+-------------------+
| gb-su00-r00-h00 | eth_p0_r0 | 172.16.0.0   | leaf-p0-su00-r0 | swp1s0    | 172.16.0.1      | east-west         |
| gb-su00-r00-h00 | eth_p0_r1 | 172.16.64.0  | leaf-p0-su00-r1 | swp1s0    | 172.16.64.1     | east-west         |
| gb-su00-r00-h00 | eth_p0_r2 | 172.16.128.0 | leaf-p0-su00-r2 | swp1s0    | 172.16.128.1    | east-west         |
| gb-su00-r00-h00 | eth_p0_r3 | 172.16.192.0 | leaf-p0-su00-r3 | swp1s0    | 172.16.192.1    | east-west         |
| gb-su00-r00-h00 | eth_p1_r0 | 172.20.0.0   | leaf-p1-su00-r0 | swp1s0    | 172.20.0.1      | east-west         |
| gb-su00-r00-h00 | eth_p1_r1 | 172.20.64.0  | leaf-p1-su00-r1 | swp1s0    | 172.20.64.1     | east-west         |
| ...                | ...       | ...          | ...             | ...       | ...             | ...               |
| ...                | ...       | ...          | ...             | ...       | ...             | ...               |
| gb-su01-r00-h01 | eth_p1_r0 | 172.20.1.2   | leaf-p1-su01-r0 | swp1s1    | 172.20.1.3      | east-west         |
| gb-su01-r00-h01 | eth_p1_r1 | 172.20.65.2  | leaf-p1-su01-r1 | swp1s1    | 172.20.65.3     | east-west         |
| gb-su01-r00-h01 | eth_p1_r2 | 172.20.129.2 | leaf-p1-su01-r2 | swp1s1    | 172.20.129.3    | east-west         |
| gb-su01-r00-h01 | eth_p1_r3 | 172.20.193.2 | leaf-p1-su01-r3 | swp1s1    | 172.20.193.3    | east-west         |
+--------------------+-----------+--------------+-----------------+-----------+-----------------+-------------------+

```

Check out the hosts' ports IP addressing, subnets, rail-IDs and other information using the `show --ip_scheme` command (partial output shown for easier review).

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool host show --ip_scheme
|+--------------------+-----------+-----------------+------+-----------+----------+------------+----------------+
| host               | port      | ip address      | rail | pod index | su index | host index | rail_subnet     |
+--------------------+-----------+-----------------+------+-----------+----------+------------+-----------------+
| gb-su00-r00-h00 | eth_p0_r0 | 172.16.0.0/31   | 0    | XX        | 0        | 0          | 172.16.0.0/18   |
| gb-su00-r00-h00 | eth_p0_r1 | 172.16.64.0/31  | 1    | XX        | 0        | 0          | 172.16.64.0/18  |
| gb-su00-r00-h00 | eth_p0_r2 | 172.16.128.0/31 | 2    | XX        | 0        | 0          | 172.16.128.0/18 |
| gb-su00-r00-h00 | eth_p0_r3 | 172.16.192.0/31 | 3    | XX        | 0        | 0          | 172.16.192.0/18 |
| gb-su00-r00-h00 | eth_p1_r0 | 172.20.0.0/31   | 0    | XX        | 0        | 0          | 172.20.0.0/18   |
| gb-su00-r00-h00 | eth_p1_r1 | 172.20.64.0/31  | 1    | XX        | 0        | 0          | 172.20.64.0/18  |
| gb-su00-r00-h00 | eth_p1_r2 | 172.20.128.0/31 | 2    | XX        | 0        | 0          | 172.20.128.0/18 |
| gb-su00-r00-h00 | eth_p1_r3 | 172.20.192.0/31 | 3    | XX        | 0        | 0          | 172.20.192.0/18 |
| ...                | ...       | ...             | ...  | ...       | ...      | ...        | ...             |
| ...                | ...       | ...             | ...  | ...       | ...      | ...        | ...             |
+--------------------+-----------+-----------------+------+-----------+----------+------------+-----------------+
```

<!-- AIR:page -->

### Network Validation

RCP provides network validation functions by checking the integrity of the switch and host configuration and connectivity checks.

**Note:** The host configuration validation commands shown below are only for your information. They are not supported on a simulated environment.

Run the switch configuration validation. The command output will show if there are any differences between the actual and the recommended configuration. Below is an example partial output.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool validation switch-config
...
...

PLAY RECAP *********************************************************************
leaf-p0-su00-r0            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p0-su00-r1            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p0-su00-r2            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p0-su00-r3            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p0-su01-r0            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p0-su01-r1            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p0-su01-r2            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p0-su01-r3            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p1-su00-r0            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p1-su00-r1            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p1-su00-r2            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p1-su00-r3            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p1-su01-r0            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p1-su01-r1            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p1-su01-r2            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
leaf-p1-su01-r3            : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
spine-p0-s00               : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
spine-p0-s01               : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
spine-p0-s02               : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
spine-p0-s03               : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
spine-p0-s04               : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
spine-p0-s05               : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
spine-p1-s00               : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
spine-p1-s01               : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
spine-p1-s02               : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
spine-p1-s03               : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
spine-p1-s04               : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
spine-p1-s05               : ok=8    changed=0    unreachable=0    failed=0    skipped=1    rescued=0    ignored=0
===============================================================================
Fetch Switch current config --------------------------------------------- 0.63s
Fetch Switch current config --------------------------------------------- 0.57s
Fail if differences are found ------------------------------------------- 0.20s
Fail if differences are found ------------------------------------------- 0.17s
Set templates dir ------------------------------------------------------- 0.13s
Show the difference ----------------------------------------------------- 0.13s
Set templates dir ------------------------------------------------------- 0.12s
Show the difference ----------------------------------------------------- 0.12s
Get desired config ------------------------------------------------------ 0.11s
Collect limitations ----------------------------------------------------- 0.10s
Expand desired config commands ------------------------------------------ 0.09s
Detect per-interface VRF usage ------------------------------------------ 0.08s
Get desired config ------------------------------------------------------ 0.08s
Detect per-interface VRF usage ------------------------------------------ 0.07s
Expand desired config commands ------------------------------------------ 0.07s
Expand current config commands ------------------------------------------ 0.07s
Expand current config commands ------------------------------------------ 0.07s
Collect limitations ----------------------------------------------------- 0.05s

```

It is possible to validate only a specific POD and SUs, use the `--limit` flag. The filter format is '<pod_id>:<su_id>,<su_id>...'

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool validation switch-config --limit '0:1'
```

The validate host configuration.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool validation host-config
```

You can use the `--debug` flag to view the actual host configuration validation commands on the screen.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool validation host-config --debug
```

Using the `--generate` flag, RCP creates a standalone `host_config_validator.py` Python script. This script is created in the `topology/out` folder within the RCP container and can be exported, allowing you to check any host configuration locally without needing RCP. This script has a built-in command syntax help via the `-h` or `--help` options. For more information and usage of this script, check out the [RCP v2.1 Documentation](http://pid/1153857).

RCP provides a basic network IP reachability check by running the `rcp-tool validation ping` command. This test performs an all-to-all ping test and verifies reachability between ConnectX-8 SuperNICs in the same rail and then between all rails. Starting with RCP **V2.1.0-GA2**, the validation supports dual-plane topologies natively — it runs a per-interface `ping -I <src-ip>` pass followed by a second `bind-to-device` pass so that traffic is forced onto the correct plane.

Run the connectivity check. If the cluster is configured correctly, all pings should succeed.

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool validation ping

TASK [Ping all other nodes] ****************************************************
ok: [gb-su00-r00-h00] => (item=ping eth_p0_r0 to 172.16.0.2)
ok: [gb-su00-r00-h00] => (item=ping eth_p0_r0 to 172.16.1.0)
ok: [gb-su00-r00-h00] => (item=ping eth_p0_r0 to 172.16.1.2)
ok: [gb-su00-r00-h00] => (item=ping eth_p0_r0 to 172.16.64.2)
...
ok: [gb-su00-r00-h00] => (item=ping eth_p1_r3 to 172.20.128.2)
ok: [gb-su00-r00-h00] => (item=ping eth_p1_r3 to 172.20.129.0)
ok: [gb-su00-r00-h00] => (item=ping eth_p1_r3 to 172.20.129.2)
ok: [gb-su00-r00-h00] => (item=ping eth_p1_r3 to 172.20.192.2)
ok: [gb-su00-r00-h00] => (item=ping eth_p1_r3 to 172.20.193.0)
ok: [gb-su00-r00-h00] => (item=ping eth_p1_r3 to 172.20.193.2)

PLAY RECAP *********************************************************************
gb-su00-r00-h00            : ok=2    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0
```

Enjoy!

<!-- AIR:tour -->
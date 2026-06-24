<!-- AIR:tour -->

# Spectrum™-X RA v2.1: Preconfigured Demo of GB 3-Tier Dual Plane (NCCL LB) Topology

This environment demonstrates a fully provisioned Spectrum™-X environment of the 3-tier dual-plane (NCCL load-balancing) topology featuring GB systems. The topology design and configuration follow the [Spectrum™-X 2.1.0 Reference Architecture for B/GB300 Systems with CX-8 SuperNICs](https://apps.nvidia.com/PID/ContentLibraries/Detail/1151337) and [NVIDIA Spectrum-X Fabric Optimized for AI Cloud - Deployment Guide v2.1.3](https://apps.nvidia.com/pid/contentlibraries/detail?id=1155261) and were **fully preconfigured** using the [Reference Configuration Playbook v2.1 - spectrum-x-rcp-V2.1.0-GA2.tar](https://apps.nvidia.com/pid/contentlibraries/detail?id=1151215) (RCP) tool.

**IMPORTANT: Make sure to read the Spectrum™-X 2.1 RA and deployment guide before taking this demo.**

In this demo environment, the SN5600 Spectrum™-4 switches run [Cumulus VX](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-vx/) 5.16.1 and the GB nodes run standard Ubuntu 22.04.2 servers with regular NICs (no ConnectX-8 SuperNICs nor GPUs are simulated). The network is preconfigured for routed EVPN (L3EVPN) with all the necessary [NVIDIA Cumulus Linux](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-linux/) (CL) switch configuration, IP addresses, and routing on the hosts. It can be [easily reconfigured to a pure L3 network configuration](#demo-configuration-using-rcp).

**NOTE:** No host packages are installed by RCP.

## Changes from the Non-Configured Guide

This demo is already configured. The `spectrum-x-rcp` Docker container image is already present on the `oob-mgmt-server`, so you do not need to install Docker, pull or load the RCP image, create RCP folders, or copy the initial `config.yaml` and `hosts` files before starting the lab. You only need to start the existing container before using RCP.

Use the steps in [Demo Configuration using RCP](#demo-configuration-using-rcp) only when you want to inspect the existing RCP configuration, clean the current fabric, modify the supported parameters, or reconfigure the demo. The linked `config.yaml` and `hosts` files are provided as references for the preconfigured state used by this lab.

<!-- AIR:page -->

# Demo Topology Overview

This Spectrum™-X demo cluster topology is comprised of 2 PODs with 2 scalable units (SUs) per POD, each SU containing two nodes from a single GB rack. Every GPU (rail) on a GB tray is one hop away from the respective GPUs (rail) on the other GB tray within a given SU.

Each of the four rails in an SU connects to a dedicated leaf switch in both planes. The two planes are identical Clos fabrics, forming a dual-plane cluster architecture. Within each plane, every leaf in the SUs is connected through a mesh topology to a dedicated rail-spine layer. This arrangement forms "rail blocks" that support intra-rail communication within the POD. Inter-rail and inter-POD communication occurs through the super-spine layer, which consists of switch groups featuring a dedicated SSP for each spine within every rail block. Both planes are identical and contain an equal number of switches.

![Demo Topology](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/mp-gb-3-tier-dp_topology.png?ref_type=heads)

***Note:*** *On first launch of the demo, devices may be placed inconsistently on the canvas. This is only cosmetic. You can drag and drop nodes on the canvas to move them.*

Device names are as follows:

- Leaf: leaf-p`<plane-id>`-pod`<pod-id>`-su`<su-id>`-r`<rail-group-id>`
- Spine: spine-p`<plane-id>`-pod`<pod-id>`-r`<rail-group-id>`-s`<spine-id>`
- Super Spine: ssp-p`<plane-id>`-group`<group-id>`-s`<ssp-id>`
- GB: gb-pod`<pod-id>`-su`<su-id>`-r`<rail-id>`-h`<host-id>`

Per-plane resources (both planes are identical):

- 16 leafs: 2 PODs × 2 SUs × 4 rail-groups
- 16 spines: 2 PODs × 4 rail-groups × 2 spines per rail-group
- 8 super-spines: 2 groups × 4 SSPs per group

The table below shows the names for POD 0, plane 0 (POD 1 and plane 1 follow the same pattern):

| __Leafs__ (pod00, plane 0) | __Spines__ (pod00, plane 0) | __Super Spines__ (plane 0) |
| -------------------------- | --------------------------- | -------------------------- |
| leaf-p0-pod00-su00-r0      | spine-p0-pod00-r00-s00      | ssp-p0-group00-s00         |
| leaf-p0-pod00-su00-r1      | spine-p0-pod00-r00-s01      | ssp-p0-group00-s01         |
| leaf-p0-pod00-su00-r2      | spine-p0-pod00-r01-s00      | ssp-p0-group00-s02         |
| leaf-p0-pod00-su00-r3      | spine-p0-pod00-r01-s01      | ssp-p0-group00-s03         |
| leaf-p0-pod00-su01-r0      | spine-p0-pod00-r02-s00      | ssp-p0-group01-s00         |
| leaf-p0-pod00-su01-r1      | spine-p0-pod00-r02-s01      | ssp-p0-group01-s01         |
| leaf-p0-pod00-su01-r2      | spine-p0-pod00-r03-s00      | ssp-p0-group01-s02         |
| leaf-p0-pod00-su01-r3      | spine-p0-pod00-r03-s01      | ssp-p0-group01-s03         |

Hosts (8 total — 2 PODs × 2 SUs × 2 nodes/SU):

| __POD 0__              | __POD 1__              |
| ---------------------- | ---------------------- |
| gb-pod00-su00-r00-h00  | gb-pod01-su00-r00-h00  |
| gb-pod00-su00-r00-h01  | gb-pod01-su00-r00-h01  |
| gb-pod00-su01-r00-h00  | gb-pod01-su01-r00-h00  |
| gb-pod00-su01-r00-h01  | gb-pod01-su01-r00-h01  |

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
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf-p0-pod00-su00-r0
ubuntu@oob-mgmt-server:~$ ssh ubuntu@gb-pod00-su00-r00-h00
```
## SSH Access

Alternatively, you can SSH into the `oob-mgmt-server` from your local machine instead of using the integrated web console. This allows you to utilize your own SSH client of choice, such as PuTTY, and enables other advantages. 

Click **Services > Services List** to view the SSH service information.

![SSH Service](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/ssh_service.png?ref_type=heads)

If your browser allows, click on the service to automatically open the service with an associated app. You can also use the information to manually SSH into the service from your SSH client.  

***Note:*** *The external host and port may change each time you spin up a new demo or start a **stored** simulation.* 

***Note:*** *On this AIR image, interactive SSH from the `oob-mgmt-server` to a switch or host **does require the password** (`Cumu1usLinux!` for `cumulus@…`, `nvidia` for `ubuntu@…`). RCP itself does not prompt you for these — it picks them up automatically from `ansible_ssh_pass` / `ansible_become_pass` in the `inventory/hosts` file.*

```bash
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf-p0-pod00-su00-r0
```

View further information and step-by-step instructions in the NVIDIA Air User Guide [here](https://docs.nvidia.com/networking-ethernet-software/nvidia-air/Quick-Start/#services). 

Read about SSH advantages and watch a step-by-step instructional video for enabling SSH in your simulations with PuTTY [here](https://developer.nvidia.com/blog/connect-simulations-with-the-real-world-using-nvidia-air-services).

<!-- AIR:page -->

# E-W Network Configuration 

This demo provides access to a fully provisioned Spectrum-X™ GB three-tier dual-plane environment. Use the deployment guide to review the configuration for both the hosts and switches. The guide includes also configuration examples, desired network state instructions, and verification commands to validate the E-W configuration. The demo starts in an L3EVPN fabric configuration, which you can modify using RCP and then revalidate the updated configuration.

Log in to the switches and hosts to inspect their configurations. Use the verification commands from the deployment guide and compare the outputs with the expected states outlined in each section. You can also view the switch running configuration and the Netplan files on the hosts by using the commands provided below.

**Note:** Since this is a virtualized environment, some aspects of the configuration verification—particularly on the hosts (such as missing packages)—may differ from the expected results.

Switch:
```bash
cumulus@leaf-p0-pod00-su00-r0:mgmt:~$ nv config show
cumulus@leaf-p0-pod00-su00-r0:mgmt:~$ nv config show -o commands
cumulus@leaf-p0-pod00-su00-r0:mgmt:~$ cat /etc/nvue.d/startup.yaml
```
Host:
```bash
ubuntu@gb-pod00-su00-r00-h00:~$ cat /etc/netplan/cx_config.yaml
```

<!-- AIR:page -->

## Demo Configuration using RCP

This demo was fully provisioned with RCP. RCP is preinstalled as a Docker container image on the `oob-mgmt-server`, but the container might not be running immediately after the demo launches.

To view the currently running docker containers:
```bash
ubuntu@oob-mgmt-server:~$ sudo docker ps -a
CONTAINER ID   IMAGE                     COMMAND                  CREATED        STATUS                     PORTS     NAMES
89c3eac92ca7   spectrum-x-rcp:dad76bb0   "/root/spectrum-x-rc…"   25 hours ago   Exited (137) 7 hours ago             spectrum-x-rcp
```

The `spectrum-x-rcp` container is already present. Start the container:
```bash
ubuntu@oob-mgmt-server:~$ sudo docker start spectrum-x-rcp
spectrum-x-rcp
```

Then verify that it is running:
```bash
ubuntu@oob-mgmt-server:~$ sudo docker ps
CONTAINER ID   IMAGE                     COMMAND                  CREATED        STATUS         PORTS     NAMES
89c3eac92ca7   spectrum-x-rcp:dad76bb0   "/root/spectrum-x-rc…"   25 hours ago   Up 4 seconds             spectrum-x-rcp
```

**This guide covers the RCP configuration and commands for setting up and reconfiguring this demo. For more details on how to install and use RCP, check out the [Spectrum™-X RCP v2.1: Non-Configured GB 2-Tier Dual Plane Topology](https://ngc.air-inside.nvidia.com/demos?demo=83a6595f-4688-4488-a80a-c55e4cb1c6a6) demo in the NVIDIA Air Marketplace and the [RCP documentation](https://apps.nvidia.com/pid/contentlibraries/detail?id=1153857)**

If you wish to reconfigure this demo for a different deployment type (such as pure L3 or L3EVPN), select an alternate IP version (IPv4 or IPv6), adjust telemetry settings, or modify host-leaf IP addressing, you can achieve this by updating the RCP configuration file.

Enter the RCP container's bash:

```bash
ubuntu@oob-mgmt-server:~$ sudo docker exec -it spectrum-x-rcp /bin/bash
```

RCP configures the network based on the parameters set in `config.yaml`. It is the main configuration file and located in the `/root/spectrum-x-rcp/config` folder inside the Docker container. `config.yaml` defines the cluster scale, topology, and many other desired configuration parameters.

The following configuration parameters were set in `config.yaml` to configure this demo. All other parameters are either not supported in Air, or are not relevant for this demo. Do not modify any other parameters. You can read more about RCP parameters in the [RCP documentation](https://apps.nvidia.com/pid/contentlibraries/detail?id=1153857).

**Note:** You can view/download the prebuilt [`config.yaml`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-3-tier-dp/config.yaml) and [`hosts`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-3-tier-dp/hosts) files used in this demo from this repository.

- `is_simulation`: `true` # True | False
- `pod_num`: `1`  # 1-32, only relevant to 3-tier topologies, ignored for 2-tier.
- `pod_size`: `2` # 1-64, Number of SUs per POD.
- `topology`: `"3-tier"` # 2-tier | 2-tier-poc | 3-tier
- `system_type`: `"gb"` # h100 | gb | b300
- `nic_type`: `"ConnectX-8"`  # BlueField-3 | ConnectX-7 | ConnectX-8
- `overlay`: `"l3evpn"` # none | l3evpn
- `l3evpn_config`: `{"vrf": "tenant1", "vni": 4001}`
- `ip_version`: `"ipv4"` # ipv4 | ipv6
- `planes_num`: `2` # 1 (for ConnectX-7, BlueField-3) | 2/4 (for ConnectX-8)
- `cx_card_breakout`: `2` # 1 (for ConnectX-7, BlueField-3) | 2/4 (for ConnectX-8)
- `leaf_downlinks_breakout`: `2`
- `switch_breakout`: `2` # leaf-spine and spine-ssp breakout
- `host_first_octet`: `"10"`
- `leaf_rails`: `1`
- `telemetry_histogram`: `"internal"` # none | internal | netq
- `telemetry_otlp_destinations`:
   - telemetry_otlp_dest: "192.168.200.1"
   - telemetry_otlp_port: 4317

As this is a prebuilt topology, you can only reconfigure the `host_first_octet`, `overlay` type and `l3evpn_config`, `ip_version`, and telemetry-related parameters. The rest of the parameters above must not be changed.

**Note:** IPv6 addressing is not supported with the L3EVPN deployment type.

Here are the available parameters to reconfigure the fabric:

- `overlay`: `"l3evpn"` # none | l3evpn
- `l3evpn_config`: `{"vrf": "tenant1", "vni": 4001}`
- `ip_version`: `"ipv4"` # ipv4 | ipv6
- `host_first_octet`: `"172"`
- `telemetry_histogram`: `"internal"` # none | internal | netq
- `telemetry_otlp_destinations`:
   - telemetry_otlp_dest: "192.168.200.1"
   - telemetry_otlp_port: 4317

**IMPORTANT:** As this environment is already preconfigured, before reconfiguring, make sure to revert the configuration to its defaults using the below commands.

To revert the configuration, use the `clean` command. You can use the `all` option to clear the configuration from *all* devices using a single command:

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool all clean
```

Alternatively, you can clear the configuration per device type:

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool switch clean
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool host clean
```

Here is an example of a pure L3 cluster configuration based on IPv6 addresing.

- `overlay`: `"none"` # none | l3evpn
- `ip_version`: `"ipv6"` # ipv4 | ipv6

**Note:** When setting `ip_version`: `"ipv6"`, `l3evpn_config` and `host_first_octet` are ignored.

*In case the file is damaged or you want to revert it to demo default settings, you can restore it by downloading the prebuilt [`config.yaml`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-3-tier-dp/config.yaml) and [`hosts`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-3-tier-dp/hosts) files used in this demo from this repository.

Remove the corrupt `config.yaml`:
```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rm config/config.yaml
```
Restore `config.yaml` for this demo from repository:
```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp/config # wget https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-3-tier-dp/config.yaml
```

Once the current demo configuration is restored, reconfigure the demo using:

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool all configure
```
or

```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool switch configure
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rcp-tool host configure
```

RCP provides a basic network IP reachability check by running the `rcp-tool validation ping` command. This test performs an all-to-all ping test and verifies reachability between ConnectX-8 SuperNICs in the same rail and then between all rails.

**Note:** In the current RCP release, PING all-to-all validation is not supported for dual-plane topologies.

<!-- AIR:page -->


If you experience any issues with this demo, have questions about Spectrum-X RA or the deployment guide, or notice a problem, please don’t hesitate to contact the Spectrum TME team.

Enjoy!

<!-- AIR:tour -->

<!-- AIR:tour -->

# Spectrum™-X RA v2.1: Preconfigured Demo of H100 3-Tier Dual Plane (NCCL LB) Topology

This environment demonstrates a fully provisioned Spectrum™-X environment of the 3-tier dual-plane (NCCL load-balancing) topology featuring H100 systems. The topology design and configuration follow the [Spectrum™-X 2.1.0 Reference Architecture for B/GB300 Systems with CX-8 SuperNICs](https://apps.nvidia.com/PID/ContentLibraries/Detail/1151337) and [NVIDIA Spectrum-X Fabric Optimized for AI Cloud - Deployment Guide v2.1.3](https://apps.nvidia.com/pid/contentlibraries/detail?id=1155261) and were **fully preconfigured** using the [Reference Configuration Playbook v2.1 - spectrum-x-rcp-V2.1.0-GA2.tar](https://apps.nvidia.com/pid/contentlibraries/detail?id=1151215) (RCP) tool.

**IMPORTANT: Make sure to read the Spectrum™-X 2.1 RA and deployment guide before taking this demo.**

In this demo environment, the SN5600 Spectrum™-4 switches run [Cumulus VX](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-vx/) 5.16.1 and the H100 nodes run standard Ubuntu 22.04.2 servers with regular NICs (no ConnectX-8 SuperNICs nor GPUs are simulated). The network is preconfigured for routed EVPN (L3EVPN) with all the necessary [NVIDIA Cumulus Linux](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-linux/) (CL) switch configuration, IP addresses, and routing on the hosts. It can be [easily reconfigured to a pure L3 network configuration](#demo-configuration-using-rcp).

**NOTE:** No host packages are installed by RCP.

<!-- AIR:page -->

# Demo Topology Overview

This Spectrum™-X demo cluster topology is comprised of 1 POD with 2 scalable units (SUs), each SU containing two H100 nodes (4 active hosts in AIR).

Each SU has 4 leaf switches (rails 0–3) connected through spine switches to super-spine groups (8 leafs, 8 spines, and 4 super-spines total).

![Demo Topology](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/mp-bf-3-tier_topology.png?ref_type=heads)

***Note:*** *On first launch of the demo, devices may be placed inconsistently on the canvas. This is only cosmetic. You can drag and drop nodes on the canvas to move them.*

Device names are as follows:

- Leaf: leaf-pod`<pod-id>`-su`<su-id>`-r`<rail-id>`
- Spine: spine-pod`<pod-id>`-r`<rail-group-id>`-s`<spine-id>`
- Super Spine: ssp-group`<group-id>`-s`<ssp-id>`
- H100: hgx-pod`<pod-id>`-su`<su-id>`-h`<host-id>`

Per-POD resources (pod00 shown below):

| __Leafs__ (pod00) | __Spines__ (pod00) | __Super Spines__ |
|  --------------------------  |  ---------------------------  |  --------------------------  |
| leaf-pod00-su00-r0 | spine-pod00-r0-s00 | ssp-group00-s00 |
| leaf-pod00-su00-r1 | spine-pod00-r0-s01 | ssp-group00-s01 |
| leaf-pod00-su00-r2 | spine-pod00-r1-s00 | ssp-group01-s00 |
| leaf-pod00-su00-r3 | spine-pod00-r1-s01 | ssp-group01-s01 |
| leaf-pod00-su01-r0 | spine-pod00-r2-s00 |  |
| leaf-pod00-su01-r1 | spine-pod00-r2-s01 |  |
| leaf-pod00-su01-r2 | spine-pod00-r3-s00 |  |
| leaf-pod00-su01-r3 | spine-pod00-r3-s01 |  |

Hosts (4 total — 1 POD × 2 SUs × 2 nodes/SU):

| __Hosts__ (pod00) |
|  ----------------------  |
| hgx-pod00-su00-h00 |
| hgx-pod00-su00-h01 |
| hgx-pod00-su01-h00 |
| hgx-pod00-su01-h01 |



<!-- AIR:page -->

# Demo Device Access

After the demo is loaded, double click any node to access its console.

![Console](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/oob_srv.png?ref_type=heads)

![Console_2](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/console.png?ref_type=heads)

Use the default access credentials to log in to the `oob-mgmt-server`. You will be prompted to change the password:

- Username: ***ubuntu***
- Password: ***nvidia***

Log in to H100 nodes with the following credentials:

- Username: ***ubuntu***
- Password: ***nvidia***

Log in to Cumulus switches with the following credentials:

- Username: ***cumulus***
- Password: ***Cumu1usLinux!***

You can also access any device from the `oob-mgmt-server` with SSH:

```bash
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf-pod00-su00-r0
ubuntu@oob-mgmt-server:~$ ssh ubuntu@hgx-pod00-su00-h00
```
## SSH Access

Alternatively, you can SSH into the `oob-mgmt-server` from your local machine instead of using the integrated web console. This allows you to utilize your own SSH client of choice, such as PuTTY, and enables other advantages. 

Click **Services > Services List** to view the SSH service information.

![SSH Service](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/ssh_service.png?ref_type=heads)

If your browser allows, click on the service to automatically open the service with an associated app. You can also use the information to manually SSH into the service from your SSH client.  

***Note:*** *The external host and port may change each time you spin up a new demo or start a **stored** simulation.* 

***Note:*** *On this AIR image, interactive SSH from the `oob-mgmt-server` to a switch or host **does require the password** (`Cumu1usLinux!` for `cumulus@…`, `nvidia` for `ubuntu@…`). RCP itself does not prompt you for these — it picks them up automatically from `ansible_ssh_pass` / `ansible_become_pass` in the `inventory/hosts` file.*

```bash
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf-pod00-su00-r0
```

View further information and step-by-step instructions in the NVIDIA Air User Guide [here](https://docs.nvidia.com/networking-ethernet-software/nvidia-air/Quick-Start/#services). 

Read about SSH advantages and watch a step-by-step instructional video for enabling SSH in your simulations with PuTTY [here](https://developer.nvidia.com/blog/connect-simulations-with-the-real-world-using-nvidia-air-services).

<!-- AIR:page -->

# E-W Network Configuration 

This demo provides access to a fully provisioned Spectrum-X™ H100 three-tier dual-plane environment. Use the deployment guide to review the configuration for both the hosts and switches. The guide includes also configuration examples, desired network state instructions, and verification commands to validate the E-W configuration. The demo starts in an L3EVPN fabric configuration, which you can modify using RCP and then revalidate the updated configuration.

Log in to the switches and hosts to inspect their configurations. Use the verification commands from the deployment guide and compare the outputs with the expected states outlined in each section. You can also view the switch running configuration and the Netplan files on the hosts by using the commands provided below.

**Note:** Since this is a virtualized environment, some aspects of the configuration verification—particularly on the hosts (such as missing packages)—may differ from the expected results.

Switch:
```bash
cumulus@leaf-pod00-su00-r0:mgmt:~$ nv config show
cumulus@leaf-pod00-su00-r0:mgmt:~$ nv config show -o commands
cumulus@leaf-pod00-su00-r0:mgmt:~$ cat /etc/nvue.d/startup.yaml
```
Host:
```bash
ubuntu@ubuntu:~$ cat /etc/netplan/cx_config.yaml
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

**This guide covers the RCP configuration and commands for setting up and reconfiguring this demo. For more details on how to install and use RCP, check out the [0 Spectrum™-X RCP v2.1: Non-Configured GB 3-Tier Dual Plane Topology](https://air-inside.nvidia.com/demos?demo=6a6a1f62-943e-4827-a365-c286d73834c2) demo in the NVIDIA Air Marketplace and the [RCP documentation](https://apps.nvidia.com/pid/contentlibraries/detail?id=1153857)**

If you wish to reconfigure this demo for a different deployment type (such as pure L3 or L3EVPN), select an alternate IP version (IPv4 or IPv6), adjust telemetry settings, or modify host-leaf IP addressing, you can achieve this by updating the RCP configuration file.

Enter the RCP container's bash:

```bash
ubuntu@oob-mgmt-server:~$ sudo docker exec -it spectrum-x-rcp /bin/bash
```

RCP configures the network based on the parameters set in `config.yaml`. It is the main configuration file and located in the `/root/spectrum-x-rcp/config` folder inside the Docker container. `config.yaml` defines the cluster scale, topology, and many other desired configuration parameters.

The following configuration parameters were set in `config.yaml` to configure this demo. All other parameters are either not supported in Air, or are not relevant for this demo. Do not modify any other parameters. You can read more about RCP parameters in the [RCP documentation](https://apps.nvidia.com/pid/contentlibraries/detail?id=1153857).

**Note:** You can view/download the prebuilt [`config.yaml`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-bf-3-tier/config.yaml) and [`hosts`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-bf-3-tier/hosts) files used in this demo from this repository.

- `is_simulation`: `true` # True | False
- `pod_num`: `1`  # 1-32, only relevant to 3-tier topologies, ignored for 2-tier.
- `pod_size`: `2` # 1-64, Number of SUs per POD.
- `topology`: `"3-tier"` # 2-tier | 2-tier-poc | 3-tier
- `system_type`: `"h100"` # h100 | gb | b300
- `nic_type`: `"BlueField-3"`  # BlueField-3 | ConnectX-7 | ConnectX-8
- `overlay`: `"l3evpn"` # none | l3evpn
- `l3evpn_config`: `{"vrf": "tenant1", "vni": 4001}`
- `ip_version`: `"ipv4"` # ipv4 | ipv6
- `planes_num`: `1` # 1 (for ConnectX-7, BlueField-3) | 2/4 (for ConnectX-8)
- `cx_card_breakout`: `1` # 1 (for ConnectX-7, BlueField-3) | 2/4 (for ConnectX-8)
- `leaf_downlinks_breakout`: `2`
- `switch_breakout`: `2` # leaf-spine and spine-ssp breakout
- `host_first_octet`: `"10"`
- `leaf_rails`: `2`
- `telemetry_histogram`: `"internal"` # none | internal | netq

As this is a prebuilt topology, you can only reconfigure the `host_first_octet`, `overlay` type and `l3evpn_config`, `ip_version`, and telemetry-related parameters. The rest of the parameters above must not be changed.

**Note:** IPv6 addressing is not supported with the L3EVPN deployment type.

Here are the available parameters to reconfigure the fabric:

- `overlay`: `"l3evpn"` # none | l3evpn
- `l3evpn_config`: `{"vrf": "tenant1", "vni": 4001}`
- `ip_version`: `"ipv4"` # ipv4 | ipv6
- `host_first_octet`: `"172"`
- `telemetry_histogram`: `"internal"` # none | internal | netq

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

*In case the file is damaged or you want to revert it to demo default settings, you can restore it by downloading the prebuilt [`config.yaml`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-bf-3-tier/config.yaml) and [`hosts`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-bf-3-tier/hosts) files used in this demo from this repository.

Remove the corrupt `config.yaml`:
```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rm config/config.yaml
```
Restore `config.yaml` for this demo from repository:
```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp/config # wget https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-bf-3-tier/config.yaml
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

RCP provides a basic network IP reachability check by running the `rcp-tool validation ping` command. This test does all-to-all PING test and verifies reachability between ConnectX-8 SuperNICs in the same rail and then between all rails.

**Note:** In the current RCP release, PING all-to-all validation is not supported for dual-plane topologies.

<!-- AIR:page -->


If you experience any issues with this demo, have questions about Spectrum-X RA or the deployment guide, or notice a problem, please don’t hesitate to contact the Spectrum TME team.

Enjoy!

<!-- AIR:tour -->
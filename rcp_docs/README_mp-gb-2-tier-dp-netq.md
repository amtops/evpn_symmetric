<!-- AIR:tour -->

# Spectrum™-X RA v2.1: Preconfigured Demo of GB 2-Tier Dual Plane (NCCL LB) Topology with NetQ

This environment demonstrates a fully provisioned Spectrum™-X environment of the 2-tier dual-plane (NCCL load-balancing) topology featuring GB systems, with NetQ telemetry preconfigured. The topology design and configuration follow the [Spectrum™-X 2.1.0 Reference Architecture for B/GB300 Systems with CX-8 SuperNICs](https://apps.nvidia.com/PID/ContentLibraries/Detail/1151337) and [NVIDIA Spectrum-X Fabric Optimized for AI Cloud - Deployment Guide v2.1.3](https://apps.nvidia.com/pid/contentlibraries/detail?id=1155261) and were **fully preconfigured** using the [Reference Configuration Playbook v2.1 - spectrum-x-rcp-V2.1.0-GA2.tar](https://apps.nvidia.com/pid/contentlibraries/detail?id=1151215) (RCP) tool.

**IMPORTANT: Make sure to read the Spectrum™-X 2.1 RA and deployment guide before taking this demo.**

In this demo environment, the SN5600 Spectrum™-4 switches run [Cumulus VX](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-vx/) 5.16.1 and the GB nodes run standard Ubuntu 22.04.2 servers with regular NICs (no ConnectX-8 SuperNICs nor GPUs are simulated). The network is preconfigured to a routed EVPN (L3EVPN) cluster with all the necessary [NVIDIA Cumulus Linux](https://www.nvidia.com/en-us/networking/ethernet-switching/cumulus-linux/) (CL) switch configuration, IP addresses, and routing on the hosts. It can be [easily reconfigured to a pure L3 network configuration](#demo-configuration-using-rcp).

**NOTE:** No host packages are installed by RCP.

## Changes from the Non-Configured Guide

This demo is already configured. The `spectrum-x-rcp` Docker container image is already present on the `oob-mgmt-server`, so you do not need to install Docker, pull or load the RCP image, create RCP folders, or copy the initial `config.yaml` and `hosts` files before starting the lab. You only need to start the existing container before using RCP.

Use the steps in [Demo Configuration using RCP](#demo-configuration-using-rcp) only when you want to inspect the existing RCP configuration, clean the current fabric, modify the supported parameters, or reconfigure the demo. The linked `config.yaml` and `hosts` files are provided as references for the preconfigured state used by this lab.

<!-- AIR:page -->

# Demo Topology Overview

This Spectrum™-X demo cluster topology is comprised of 2 scalable units (SU) with two nodes from a single GB rack. Every GPU (rail) on a GB tray is one hop away from the respective GPUs (rail) on the other GB tray within a given SU.

Each of the four rails in the SU connects to a dedicated leaf switch in both planes (rail-optimized design). The two planes are identical Clos fabrics, forming a dual-plane cluster architecture. Within each plane, every leaf rail in the SUs is connected through a mesh topology to a spine layer that enables intra- and inter-rail communication. Both planes are identical and contain an equal number of switches.

![Demo Topology](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/mp-gb-2-tier-dp-netq_topology.png?ref_type=heads)

***Note:*** *On first launch of the demo, devices may be placed inconsistently on the canvas. This is only cosmetic. You can drag and drop nodes on the canvas to move them.*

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

# E-W Network Configuration 

This demo provides access to a fully provisioned Spectrum-X™ GB two-tier dual-plane environment with NetQ telemetry. Use the deployment guide to review the configuration for both the hosts and switches. The guide also includes configuration examples, desired network state instructions, and verification commands to validate the E-W configuration. The demo starts in an L3EVPN fabric configuration, which you can modify using RCP and then revalidate the updated configuration.

Log in to the switches and hosts to inspect their configurations. Use the verification commands from the deployment guide and compare the outputs with the expected states outlined in each section. You can also view the switch running configuration and the Netplan files on the hosts by using the commands provided below.

**Note:** Since this is a virtualized environment, some aspects of the configuration verification—particularly on the hosts (such as missing packages)—may differ from the expected results.

Switch:
```bash
cumulus@leaf-p0-su00-r0:mgmt:~$ nv config show
cumulus@leaf-p0-su00-r0:mgmt:~$ nv config show -o commands
cumulus@leaf-p0-su00-r0:mgmt:~$ cat /etc/nvue.d/startup.yaml
```
Host:
```bash
ubuntu@gb-su00-r00-h00:~$ cat /etc/netplan/cx_config.yaml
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

**This guide covers the RCP configuration and commands for setting up and reconfiguring this demo. For more details on how to install and use RCP, check out the [Spectrum™-X RCP v2.1: Non-Configured GB 2-Tier Dual Plane Topology](https://ngc.air-inside.nvidia.com/demos?demo=83a6595f-4688-4488-a80a-c55e4cb1c6a6)  demo in the NVIDIA Air Marketplace and the [RCP documentation](https://apps.nvidia.com/pid/contentlibraries/detail?id=1153857)**

If you wish to reconfigure this demo for a different deployment type (such as pure L3 or L3EVPN), select an alternate IP version (IPv4 or IPv6), adjust telemetry settings, or modify host-leaf IP addressing, you can achieve this by updating the RCP configuration file.

Enter the RCP container's bash:

```bash
ubuntu@oob-mgmt-server:~$ sudo docker exec -it spectrum-x-rcp /bin/bash
```

RCP configures the network based on the parameters set in `config.yaml`. It is the main configuration file and located in the `/root/spectrum-x-rcp/config` folder inside the Docker container. `config.yaml` defines the cluster scale, topology, and many other desired configuration parameters.

The following configuration parameters were set in `config.yaml` to configure this demo. All other parameters are either not supported in Air, or are not relevant for this demo. Do not modify any other parameters. You can read more about RCP parameters in the [RCP documentation](https://apps.nvidia.com/pid/contentlibraries/detail?id=1153857).

**Note:** You can view/download the prebuilt [`config.yaml`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-2-tier-dp-netq/config.yaml) and [`hosts`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-2-tier-dp-netq/hosts) files used in this demo from this repository.

- `is_simulation`: `true` # True | False
- `pod_num`: `1`  # 1-32, only relevant to 3-tier topologies, ignored for 2-tier.
- `pod_size`: `2` # 1-64, Number of SUs per POD.
- `topology`: `"2-tier"` # 2-tier | 2-tier-poc | 3-tier
- `system_type`: `"gb"` # h100 | gb | b300
- `nic_type`: `"ConnectX-8"`  # BlueField-3 | ConnectX-7 | ConnectX-8
- `overlay`: `"l3evpn"` # none | l3evpn
- `l3evpn_config`: `{"vrf": "tenant1", "vni": 4001}`
- `ip_version`: `"ipv4"` # ipv4 | ipv6
- `planes_num`: `2` # 1 (for ConnectX-7, BlueField-3) | 2/4 (for ConnectX-8)
- `cx_card_breakout`: `2` # 1 (for ConnectX-7, BlueField-3) | 2/4 (for ConnectX-8)
- `leaf_downlinks_breakout`: `2`
- `switch_breakout`: `2` # leaf-spine and spine-ssp breakout
- `host_first_octet`: `"172"`
- `leaf_rails`: `1`
- `telemetry_histogram`: `"netq"` # none | internal | netq

As this is a prebuilt topology, you can only reconfigure the `host_first_octet`, `overlay` type and `l3evpn_config`, `ip_version`, and telemetry-related parameters. The rest of the parameters above must not be changed.

**Note:** IPv6 addressing is not supported with the L3EVPN deployment type.

Here are the available parameters to reconfigure the fabric:

- `overlay`: `"l3evpn"` # none | l3evpn
- `l3evpn_config`: `{"vrf": "tenant1", "vni": 4001}`
- `ip_version`: `"ipv4"` # ipv4 | ipv6
- `host_first_octet`: `"172"`
- `telemetry_histogram`: `"netq"` # none | internal | netq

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

Here is an example of a pure L3 cluster configuration.

- `overlay`: `"none"` # none | l3evpn

**Note:** When setting `ip_version`: `"ipv6"`, `l3evpn_config` and `host_first_octet` are ignored.

*In case the file is damaged or you want to revert it to demo default settings, you can restore it by downloading the prebuilt [`config.yaml`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-2-tier-dp-netq/config.yaml) and [`hosts`](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-2-tier-dp-netq/hosts) files used in this demo from this repository.

Remove the corrupt `config.yaml`:
```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp # rm config/config.yaml
```
Restore `config.yaml` for this demo from repository:
```bash
spectrum-x-rcp:V2.1.0-GA2 ~/spectrum-x-rcp/config # wget https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/configs/mp-gb-2-tier-dp-netq/config.yaml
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

<!-- AIR:page -->

# E-W Network Monitoring

You can monitor the Spectrum-X™ fabric using several telemetry options, including NetQ, OTLP, gNMI, and DTS. This demo provides partial fabric monitoring through the built-in NetQ in Air. Check out the [NVIDIA NetQ User Guide](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/) to learn more about NetQ.


For additional details about telemetry for east-west (E-W) fabric monitoring, refer to the Fabric Telemetry section in the [Deployment Guide](https://apps.nvidia.com/pid/contentlibraries/detail?id=1155261).

**NOTE: In this virtual environemt, you can't monitor hardware-related features and events such as Adaptive-Routing, ASIC buffers and histograms, OTLP, DTS, etc.**

## NetQ Access

In this environment, NetQ itself and the NetQ agents are preconfigured for use out-of-box with this demo. Access NetQ through the HTTPS NetQ service:

1. Go to **Services** and copy the **HTTPS-NETQ** service address by clicking the clipboard icon.

     ![alt text](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/netq_services.png?ref_type=heads)

2. Paste the copied address into a new browser tab.

     ![chrome](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/netq_chrome.png?ref_type=heads)

3. If your browser shows a security warning, click **Advanced** and proceed to the site.
4. Click **Launch UI**.
![alt text](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/netq_launch_ui.png?ref_type=heads)
5. Log in with username `admin` and password `admin`. NetQ will prompt you to change the password.
![alt text](https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules/-/raw/evpn_demo_nvue_5.16/rcp_docs/images/netq_login.png?ref_type=heads)

***Note:*** *Depending on resource load and topology size, you may see NetQ agents in a **rotten** state or display no information. If this occurs, allow several minutes for data collection before exploring NetQ.*

<!-- AIR:page -->

## NetQ Monitoring

When you log into NetQ, you’ll see an East-West [workbench](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/NetQ-Overview/NetQ-User-Interface-Overview/Focus-Your-Montoring-Using-Workbenches/) called the **Fabric Dashboard**. This dashboard highlights key telemetry for the fabric, such as link and event status, sensor health, queue usage, and more. The information is presented in [cards](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/NetQ-Overview/NetQ-User-Interface-Overview/Access-Data-with-Cards/) but can be accessed via dedicated sections.

From the main workbench, you can open the [Topology View](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Monitor-Operations/Topology-View/) to visualize the fabric’s topology and connectivity details. By hovering over or clicking elements in the topology map, you can access information about software versions, IPs, links, and bandwidth. The topology can be presented either by network tiers—summarizing devices by switch role (leaf, spine, etc.)—or by showing all devices and their connections in detail. Device or link selections reveal additional hardware, operating system, resource, and link bandwidth data.
You can also edit the topology map, assign roles to devices, and create queries to filter specific devices. 

<!-- AIR:page -->

### NetQ Validation Checks

**Topology Validation**

NetQ enables you to validate that the network topology matches your intended design by comparing the active topology—derived from LLDP telemetry data—with a topology blueprint you upload in Graphviz DOT format (or JSON). This process checks the current network layout against your blueprint, helping you identify discrepancies such as incorrect connections or missing devices. The results highlight devices and links that fail validation, along with specific cabling issues detected by NetQ.

For more information, check out the Topology Validations documentation [here](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/Validate-Network-Protocol-and-Service-Operations/#topology-validations). You can use the topology JSON file from the demo repository as an example. 

***Note:*** *Because the simulation is running in a simulated environment, it is expected for the `unconnected` links and Air internal devices fail.*

**Protocols and Services Validation**

Alongside topology validation, NetQ gives you a holistic view of your network’s overall health, allowing you to quickly gauge the current state of operations. The [Validate Overall Network Health](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/Validate-Overall-Network-Health/) feature provides a high-level summary to help you identify potential issues at a glance.
Fabric validation enables you to verify critical protocols and services within your fabric—ensuring that essential elements are functioning correctly. Refer to the [documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/Validate-Network-Protocol-and-Service-Operations/) for comprehensive details on protocol and service validation, including a [list](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Validate-Operations/Validation-Checks/) of all available validation checks that you can run on your infrastructure.

Check out the recommended validation checks for Spectrum™-X clusters in the [Deployment Guide](https://apps.nvidia.com/pid/contentlibraries/detail?id=1155261).

***Note:*** *Due to resource utilization, some validation checks may be slow or unavailable in NVIDIA Air.*

<!-- AIR:page -->

### NetQ Events

NetQ [Events](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Manage-Events-and-Notifications/Monitor-System-Events/) provide both real-time and historical visibility into network-wide events, accessible through the GUI or CLI. The default **Events card** on the NetQ workbench delivers an instant overview of fabric operations—including changes, reconfigurations, and failure notifications. You can expand the card for a more detailed view or switch to the full **Events dashboard**, where events can be filtered by device, type, severity, and time frame. Additionally, NetQ allows you to suppress unwanted or noisy events, ensuring that only the most relevant notifications appear in your dashboard.

Learn more on the [Monitor Events](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Manage-Events-and-Notifications/Monitor-System-Events/) documentation page.

### RoCE and Adaptive Routing

With NetQ you can use the **Adaptive Routing** dashboard to view switches with adaptive routing capabilities, events related to adaptive routing, RoCE settings, and egress queue lengths in the form of histograms. You can also check the adaptive routing configuration from NetQ CLI using `netq show adaptive routing config global` and `netq show adaptive routing config interface` commands.

Check out the [Adaptive Routing](https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Monitor-Operations/Monitor-Adaptive-Routing/) monitoring documentation page for more information.

<!-- AIR:page -->

If you experience any issues with this demo, have questions about Spectrum-X RA or the deployment guide, or notice a problem, please don’t hesitate to contact the Spectrum TME team.

Enjoy!

<!-- AIR:tour -->

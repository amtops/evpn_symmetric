# Distributed EVPN Symmetric Routing With Multi-Homing Inventory

This repository holds the best-practice configuration for deployment of the distributed inter-subnet routing using [EVPN Symmetric](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing) control plane with SVI as gateways on the leaf (ToR) switches. In this demo, we demonstrate the all-active server redundant environment with [EVPN Multihoming](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/EVPN-Multihoming/) configuration to present EVPN fabric with **standardized L2 redundancy** on the ToR switches. We use the [NVUE Object Model](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-Object-Model/) and [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/) to accomplish that.

When using the symmetric model, each VTEP bridges and routes the traffic (ingress and egress). The layer 2 traffic is being bridged (VLAN-L2VNI) on the leaf ingress host port, then routed to special transit VNI which is used for all routed VXLAN traffic, called the L3VNI. All VXLAN traffic must be routed onto this L3VNI, tunneled across the layer 3 infrastructure, and routed off the L3VNI to the appropriate VLAN at the destination VTEP and ultimately bridged to the destination host.

In this model, the leaf switches only need to host the VLANs (mapped to VNIs) located on its rack and the L3VNI and its associated VLAN. This is because the ingress leaf switch doesn’t need to know the destination VNI. 

Multitenancy requires one L3VNI per VRF, and all switches participating in that VRF must be configured with the same L3VNI. The egress leaf uses the L3VNI to identify the VRF in which to route the packet.

Check out [Cumulus Linux documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/) for more information and examples.

Check out this [blog](https://developer.nvidia.com/blog/looking-behind-the-curtain-of-evpn-traffic-flows/) to deeper understand the EVPN traffic flows in a virtulized enironment.

EVPN Multihoming [EVPN-MH](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/EVPN-Multihoming/) is the standards-based replacement for [MLAG](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/) to provide L2 server redundancy on to the Top-of-Rack level.

When using EVPN-MH you get these benefits:
 * No peerlink (ISL) is needed between the ToR switches
 * More than two ToR can be used
 * Single BGP-EVPN control plane
 * Multi-vendor interoperability

With EVPN-MH ToR switches are divided into Ethernet Segments (ES). All segment peers synchronize their MAC database based on their unique ES-ID to forward traffic to the connected servers. 

Using the default Head-End-Replication (HER) method to replicate BUM (Broadcast, Unknown-Unicast and Multicast) overlay traffic in this deployment type is not optimal as there can be much more VTEPs than in other deployment types. So in EVPN-MH environments, we use [Protocol Independent Multicast Sparse Mode - PIM-SM](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-3/Protocol-Independent-Multicast-PIM/) to handle the BUM traffic. To forward BUM traffic to remote VTEPs, L2 VNIs (VLANs) are added to a multicast group. Then, BUM traffic is forwarded to the group member VTEPs. That way, only the group members receive the traffic rather than all VTEPs on the HER list. Each L2 VNI (VLAN) should be set to a single multicast group for optimal underlay bandwidth utilization.

Check out [EVPN BUM Traffic with PIM-SM documentation](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/EVPN-PIM/) for more information and configuration examples.

## Features and Services

This demo includes the following features and services:

 * [SVI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-2/Ethernet-Bridging-VLANs/VLAN-aware-Bridge-Mode/#vlan-layer-3-addressing) gateway and [VRR](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-2/Virtual-Router-Redundancy-VRR-and-VRRP/) for L3 server redundacy
 * [BGP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-3/Border-Gateway-Protocol-BGP/) underlay fabric using [BGP unnumbered](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-50/Layer-3/Border-Gateway-Protocol-BGP/#bgp-unnumbered) interfaces
 * [Protocol Independent Multicast - PIM](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-3/Protocol-Independent-Multicast-PIM/) to handle BUM traffic replication
 * Management, default and custom [VRFs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-3/VRFs/Virtual-Routing-and-Forwarding-VRF/) for mgmt., underlay and overlay traffic 
 * [VXLAN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/) overlay encapsulation data plane
 * [EVPN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/) overlay control plane
 * [EVPN-MH](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/EVPN-Multihoming/)
 * [Distributed inter-subnet routing using EVPN Symmetric control plane](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing)
 * [SNMP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Monitoring-and-Troubleshooting/Simple-Network-Management-Protocol-SNMP/Configure-SNMP/)
 * [NTP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/System-Configuration/Date-and-Time/Network-Time-Protocol-NTP/) service
 * [DNS](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-3/VRFs/Management-VRF/#management-vrf-and-dns) service
 * [Syslog](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Monitoring-and-Troubleshooting/#send-log-files-to-a-syslog-server) service
 * [TACACS+ Client](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/System-Configuration/Authentication-Authorization-and-Accounting/TACACS/)
 * [NVUE Snippets](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-Snippets/)

## Demo Topology Information 

### Devices

The topology consist of 10 switches running Cumulus Linux 5.1, 8 Ubuntu servers and 2 firewalls (Ubuntu).

| __Leaf__ | __Border__ | __Spine__ | __Server__ | __Firewall__ | 
| -------- | ---------- | --------- | ---------- | ------------ |
| leaf01   | border01   | spine01   | server01   | fw1          |
| leaf02   | border02   | spine02   | server02   | fw2          |
| leaf02   |            | spine03   | server03   |              |
| leaf04   |            | spine04   | server04   |              |
|          |            |           | server05   |              |
|          |            |           | server06   |              |
|          |            |           | server07   |              |
|          |            |           | server08   |              |

**Note:** `server07`, `server08`, `fw1` and `fw2` are connected to the border leaves but have no configuration. They exist in the topology for your convenience in case you want to try other technologies and configurations related to this type of EVPN environment. E.g. custom fw apps to route between VRFs or services running on the servers.

### IPAM

#### Hosts

| __Hostname__| __Interface__ | __VRF__ | __VLAN__ | __IP Address__    |
| ---------   | ------------- | ------- | -------- | ----------------- |
| server01    | eth0          | mgmt.   |          | 192.168.200.10/24 |
|             | uplink        | RED     | 10       | 10.1.10.101/24    |
| server02    | eth0          | mgmt.   |          | 192.168.200.11/24 |
|             | uplink        | RED     | 20       | 10.1.20.102/24    |
| server03    | eth0          | mgmt.   |          | 192.168.200.12/24 |
|             | uplink        | BLUE    | 30       | 10.1.30.103/24    |
| server04    | eth0          | mgmt.   |          | 192.168.200.13/24 |
|             | uplink        | RED     | 10       | 10.1.10.104/24    |
| server05    | eth0          | mgmt.   |          | 192.168.200.14/24 |
|             | uplink        | RED     | 20       | 10.1.20.105/24    |
| server06    | eth0          | mgmt.   |          | 192.168.200.15/24 |
|             | uplink        | BLUE    | 30       | 10.1.30.106/24    |
| server07    | eth0          | mgmt.   |          | 192.168.200.18/24 |
| server08    | eth0          | mgmt.   |          | 192.168.200.19/24 |
| fw1         | eth0          | mgmt.   |          | 192.168.200.20/24 |
| fw2         | eth0          | mgmt.   |          | 192.168.200.21/24 |

#### Switches

| __Hostname__| __Interface__ | __VRF__ | __VLAN__ | __IP Address__    |
| ---------   | ------------- | ------- | -------- | ----------------- |
| leaf01      | eth0          | mgmt.   |          | 192.168.200.6/24  |
|             | bond1         | RED     | 10       |                   |
|             | bond2         | RED     | 20       |                   |
|             | bond3         | BLUE    | 30       |                   |
|             | vlan10        | RED     | 10       | 10.1.10.2/24      |
|             | vlan10-v0     | RED     | 10       | 10.1.10.1/24      |
|             | vlan20        | RED     | 20       | 10.1.20.2/24      |
|             | vlan20-v0     | RED     | 20       | 10.1.20.1/24      |
|             | vlan30        | BLUE    | 30       | 10.1.30.2/24      |
|             | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24      |
|             | lo            | default |          | 10.10.10.1/32     |
| leaf02      | eth0          | mgmt.   |          | 192.168.200.7/24  |
|             | bond1         | RED     | 10       |                   |
|             | bond2         | RED     | 20       |                   |
|             | bond3         | BLUE    | 30       |                   |
|             | vlan10        | RED     | 10       | 10.1.10.3/24      |
|             | vlan10-v0     | RED     | 10       | 10.1.10.1/24      |
|             | vlan20        | RED     | 20       | 10.1.20.3/24      |
|             | vlan20-v0     | RED     | 20       | 10.1.20.1/24      |
|             | vlan30        | BLUE    | 30       | 10.1.30.3/24      |
|             | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24      |
|             | lo            | default |          | 10.10.10.2/32     |
| leaf03      | eth0          | mgmt.   |          | 192.168.200.8/24  |
|             | bond1         | RED     | 10       |                   |
|             | bond2         | RED     | 20       |                   |
|             | bond3         | BLUE    | 30       |                   |
|             | vlan10        | RED     | 10       | 10.1.10.4/24      |
|             | vlan10-v0     | RED     | 10       | 10.1.10.1/24      |
|             | vlan20        | RED     | 20       | 10.1.20.4/24      |
|             | vlan20-v0     | RED     | 20       | 10.1.20.1/24      |
|             | vlan30        | BLUE    | 30       | 10.1.30.4/24      |
|             | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24      |
|             | lo            | default |          | 10.10.10.3/32     |
| leaf04      | eth0          | mgmt.   |          | 192.168.200.9/24  |
|             | bond1         | RED     | 10       |                   |
|             | bond2         | RED     | 20       |                   |
|             | bond3         | BLUE    | 30       |                   |
|             | vlan10        | RED     | 10       | 10.1.10.5/24      |
|             | vlan10-v0     | RED     | 10       | 10.1.10.1/24      |
|             | vlan20        | RED     | 20       | 10.1.20.5/24      |
|             | vlan20-v0     | RED     | 20       | 10.1.20.1/24      |
|             | vlan30        | BLUE    | 30       | 10.1.30.5/24      |
|             | vlan30-v0     | BLUE    | 30       | 10.1.30.1/24      |
|             | lo            | default |          | 10.10.10.4/32     |
| border01    | eth0          | mgmt.   |          | 192.168.200.16/24 |
|             | lo            | default |          | 10.10.10.63/32    |
| border02    | eth0          | mgmt.   |          | 192.168.200.17/24 |
|             | lo            | default |          | 10.10.10.64/32    |
| spine01     | eth0          | mgmt.   |          | 192.168.200.2/24  |
|             | lo            | default |          | 10.10.10.101/32   |
| spine02     | eth0          | mgmt.   |          | 192.168.200.3/24  |
|             | lo            | default |          | 10.10.10.102/32   |
| spine03     | eth0          | mgmt.   |          | 192.168.200.4/24  |
|             | lo            | default |          | 10.10.10.103/32   |
| spine04     | eth0          | mgmt.   |          | 192.168.200.5/24  |
|             | lo            | default |          | 10.10.10.104/32   |

Servers are configured for access VLAN on the leaf switches. They also use a default route for `10.0.0.0/8` via the VRR interfaces - `10.1.<VLAN_ID>.1`.

### Physical Connectivity

__Hostname__| __Local Port__ | __Remote Port__ | __Remote Device__ |
----------- | -------------- | --------------- | ----------------- |
| leaf01    | swp1           | eth1(uplink)    | server01          |
|           | swp2           | eth1(uplink)    | server02          |
|           | swp3           | eth1(uplink)    | server03          |
|           | swp51          | swp1            | spine01           |
|           | swp52          | swp1            | spine02           |
|           | swp53          | swp1            | spine03           |
|           | swp54          | swp1            | spine04           |
| leaf02    | swp1           | eth2(uplink)    | server01          |
|           | swp2           | eth2(uplink)    | server02          |
|           | swp3           | eth2(uplink)    | server03          |
|           | swp51          | swp2            | spine01           |
|           | swp52          | swp2            | spine02           |
|           | swp53          | swp2            | spine03           |
|           | swp54          | swp2            | spine04           |
| leaf03    | swp1           | eth1(uplink)    | server04          |
|           | swp2           | eth1(uplink)    | server05          |
|           | swp3           | eth1(uplink)    | server06          |
|           | swp51          | swp3            | spine01           |
|           | swp52          | swp3            | spine02           |
|           | swp53          | swp3            | spine03           |
|           | swp54          | swp3            | spine04           |
| leaf04    | swp1           | eth2(uplink)    | server04          |
|           | swp2           | eth2(uplink)    | server05          |
|           | swp3           | eth2(uplink)    | server06          |
|           | swp51          | swp4            | spine01           |
|           | swp52          | swp4            | spine02           |
|           | swp53          | swp4            | spine03           |
|           | swp54          | swp4            | spine04           |
| border01  | swp1           | eth1            | server07          |
|           | swp2           | eth1            | server08          |
|           | swp3           | eth1            | fw1               |
|           | swp4           | eth1            | fw2               |
|           | swp51          | swp5            | spine01           |
|           | swp52          | swp5            | spine02           |
|           | swp53          | swp5            | spine03           |
|           | swp54          | swp5            | spine04           |
| border02  | swp1           | eth2            | server07          |
|           | swp2           | eth2            | server08          |
|           | swp3           | eth2            | fw1               |
|           | swp4           | eth2            | fw2               |
|           | swp51          | swp6            | spine01           |
|           | swp52          | swp6            | spine02           |
|           | swp53          | swp6            | spine03           |
|           | swp54          | swp6            | spine04           |

## Automation

### Ansible

To configure the topoloty to EVPN Symmetric inter-subnet routing make sure to start the Cumulus Linux Reference Topology.<br>
Then follow the below steps from a shell session on the ansible server (`oob-mgmt-server` if in NVIDIA Air)

1) Clone the `cumulus_ansible_modules` repo:
```
ubuntu@server:~$ git clone https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules
```

2) Navigate to the `evpn_demo_nvue` branch:
```bash
ubuntu@server:~$ cd cumulus_ansible_modules/
ubuntu@server:~/cumulus_ansible_modules$ git checkout evpn_demo_nvue
```

3) Test ansible server and topology devices connectivity using ansible `ping` module:
```bash
ubuntu@server:~/cumulus_ansible_modules$ ansible pod1 -i inventories/evpn_mh/hosts -m ping
fw1 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
spine01 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
spine04 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
spine03 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
fw2 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
border01 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
border02 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
spine02 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
leaf04 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
leaf01 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
leaf03 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
leaf02 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server02 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server01 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server03 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server04 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server05 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server06 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server08 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
server07 | SUCCESS => {
    "ansible_facts": {
        "discovered_interpreter_python": "/usr/bin/python"
    },
    "changed": false,
    "ping": "pong"
}
```

3) Run `nvue.yaml` ansible playbook to deploy the demo on the fabric:
```bash
ubuntu@server:~/cumulus_ansible_modules$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_mh/hosts --diff
```

### Playbook Structure

The playbooks have the following important structure:
* Variables and inventories are stored in the same directory `inventories/`
* Backup configurations are stored in `config/` folder of the invetory 
```bash
ubuntu@server:~/cumulus_ansible_modules$ cd inventories/evpn_mh/config
```

## Network Configuratrion and Connectivity Validation

### Device Access

To enable device login using its hostname, you need to set its IP address in the ansible server `etc/hosts` file. 

e.g.
```bash
192.168.200.2 spine01
192.168.200.3 spine02
192.168.200.4 spine03
192.168.200.5 spine04
192.168.200.6 leaf01
192.168.200.7 leaf02
192.168.200.8 leaf03
192.168.200.9 leaf04
192.168.200.10 server01
192.168.200.11 server02
192.168.200.12 server03
192.168.200.13 server04
192.168.200.14 server05
192.168.200.15 server06
192.168.200.16 border01
192.168.200.17 border02
192.168.200.18 server07
192.168.200.19 server08
192.168.200.20 fw1
192.168.200.21 fw2
192.168.200.250 netq-ts
```

Login to the servers and firewalls using `ubuntu` username - `ssh ubuntu@<hostname>` or `ssh ubuntu@<ip-address>`.

Default servers credentials are:<br> 
Username: ***ubuntu***<br>
Password: ***nvidia*** 
```bash
ubuntu@server:~$ ssh ubuntu@server01
```
Login to the switches using `cumulus` username - `ssh cumulus@<hostname>` or `ssh cumulus@<ip-address>`.

Default switches credentials are:<br> 
Username: ***cumulus***<br>
Password: ***CumulusLinux!*** 
```bash
ubuntu@server:~$ ssh cumulus@leaf01
```



























## Validate

### Server to Server connectivity

Log into `server01`:
```
cumulus@oob-mgmt-server:~$ ssh server01
Warning: Permanently added 'server01' (ECDSA) to the list of known hosts.
Welcome to Ubuntu 18.04.3 LTS (GNU/Linux 4.15.0-70-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Mon Nov 25 15:27:42 PST 2019

  System load:  0.0               Processes:             83
  Usage of /:   18.7% of 9.29GB   Users logged in:       0
  Memory usage: 12%               IP address for eth0:   192.168.200.14
  Swap usage:   0%                IP address for uplink: 10.1.10.101

 * Overheard at KubeCon: "microk8s.status just blew my mind".

     https://microk8s.io/docs/commands#microk8s.status

23 packages can be updated.
0 updates are security updates.


Last login: Mon Nov 25 15:00:38 2019 from 192.168.200.1
cumulus@server01:~$
```

Ping `server04` from `server01` to validate L2 intra-VLAN connectivity:
```
cumulus@server01:~$ ping 10.1.10.104
PING 10.1.10.104 (10.1.10.104) 56(84) bytes of data.
64 bytes from 10.1.10.104: icmp_seq=1 ttl=64 time=7.68 ms
64 bytes from 10.1.10.104: icmp_seq=2 ttl=64 time=4.32 ms
^C
--- 10.1.10.104 ping statistics ---
2 packets transmitted, 2 received, 0% packet loss, time 1002ms
rtt min/avg/max/mdev = 4.324/6.002/7.680/1.678 ms
```

Ping `server02` from `server01` to validate L3 inter-VLAN connectivity:
```
cumulus@server01:~$ ping 10.1.20.102
PING 10.1.20.102 (10.1.20.102) 56(84) bytes of data.
64 bytes from 10.1.20.102: icmp_seq=1 ttl=63 time=8.20 ms
64 bytes from 10.1.20.102: icmp_seq=2 ttl=63 time=5.61 ms
^C
--- 10.1.20.102 ping statistics ---
2 packets transmitted, 2 received, 0% packet loss, time 1001ms
rtt min/avg/max/mdev = 5.614/6.910/8.206/1.296 ms
```

Ping `server03` from `server01` to validate L3 inter-VLAN connectivity is not allowed between VRF:
```
cumulus@server01:~$ ping 10.1.30.103
PING 10.1.30.103 (10.1.30.103) 56(84) bytes of data.
From 10.1.10.3 icmp_seq=1 Destination Host Unreachable
From 10.1.10.3 icmp_seq=2 Destination Host Unreachable
^C
--- 10.1.30.103 ping statistics ---
2 packets transmitted, 0 received, +2 errors, 100% packet loss, time 1032ms
```

Log into `leaf01`:
```
cumulus@server01:~$ exit
logout
Connection to server01 closed.
cumulus@oob-mgmt-server:~/cumulus_ansible_modules$ ssh leaf01
Linux leaf01 4.19.0-cl-1-amd64 #1 SMP Cumulus 4.19.94-1+cl4.2.1u1 (2020-08-28) x86_64
#########################################################
#Successfully logged in to: leaf01
##########################################################
#Last login: Fri Feb 19 17:23:03 2021 from 192.168.200.1
```

Verify EVPN VNI entries on leaf01/leaf02:
```
cumulus@leaf01:mgmt:~$ net show evpn vni
VNI        Type VxLAN IF              # MACs   # ARPs   # Remote VTEPs  Tenant VRF
20         L2   vni20                 7        8        2               RED
30         L2   vni30                 6        7        2               BLUE
10         L2   vni10                 7        8        0               RED
4001       L3   vniRED                2        4        n/a             RED
4002       L3   vniBLUE               1        2        n/a             BLUE
```
Note the RD/RT used:
```
cumulus@leaf01:mgmt:~$ net show bgp evpn vni
Advertise Gateway Macip: Disabled
Advertise SVI Macip: Disabled
Advertise All VNI flag: Enabled
BUM flooding: Head-end replication
Number of L2 VNIs: 3
Number of L3 VNIs: 2
Flags: * - Kernel
  VNI        Type RD                    Import RT                 Export RT                 Tenant VRF
* 20         L2   10.10.10.1:8          65101:20                  65101:20                 RED
* 30         L2   10.10.10.1:9          65101:30                  65101:30                 BLUE
* 10         L2   10.10.10.1:4          65101:10                  65101:10                 RED
* 4002       L3   10.10.10.1:2          65101:4002                65101:4002               BLUE
* 4001       L3   10.10.10.1:3          65101:4001                65101:4001               RED
```

EVPN Ethernet Segment details:
```
cumulus@leaf01:mgmt:~$ net sh evpn es
Type: B bypass, L local, R remote, N non-DF
ESI                            Type ES-IF                 VTEPs
03:44:38:39:be:ef:aa:00:00:01  LR   bond1                 10.10.10.2
03:44:38:39:be:ef:aa:00:00:02  LR   bond2                 10.10.10.2
03:44:38:39:be:ef:aa:00:00:03  LR   bond3                 10.10.10.2
03:44:38:39:be:ef:bb:00:00:01  R    -                     10.10.10.3,10.10.10.4
03:44:38:39:be:ef:bb:00:00:02  R    -                     10.10.10.3,10.10.10.4
03:44:38:39:be:ef:bb:00:00:03  R    -                     10.10.10.3,10.10.10.4
cumulus@leaf01:mgmt:~$ net sh evpn es-evi
Type: L local, R remote
VNI      ESI                            Type
20       03:44:38:39:be:ef:aa:00:00:02  L
30       03:44:38:39:be:ef:aa:00:00:03  L
10       03:44:38:39:be:ef:aa:00:00:01  L
```

Verify MAC entries are being learned on bridge of leaf01/leaf02:
```
cumulus@leaf01:mgmt:~$ net show bridge macs dynamic

VLAN      Master  Interface  MAC                TunnelDest   State   Flags               LastSeen
--------  ------  ---------  -----------------  -----------  ------  ------------------  ----------------
10        bridge  bond1      00:60:08:69:97:ef                                           00:00:22
10        bridge  bond1      96:65:45:6d:48:90               static                      00:01:16
10        bridge  vni10      6a:0f:31:ae:3d:7a                       extern_learn        2 days, 07:48:09
10        bridge  vni10      94:8e:1c:0d:77:93                       extern_learn        2 days, 07:48:09
10        bridge  vni10      96:8e:1c:0d:77:93                       extern_learn        2 days, 07:48:05
20        bridge  bond2      cc:6e:fa:8d:ff:92                                           00:00:25
20        bridge  bond2      f2:9d:d0:59:60:5d                                           00:00:22
20        bridge  vni20      00:60:08:69:97:ef                       extern_learn        2 days, 07:48:09
20        bridge  vni20      f8:4f:db:ef:be:8b                       extern_learn        2 days, 07:48:09
20        bridge  vni20      fa:4f:db:ef:be:8b                       extern_learn        2 days, 07:48:05
30        bridge  bond3      ea:77:bb:f1:a7:ca               static                      00:02:29
30        bridge  vni30      00:60:08:69:97:ef                       extern_learn        00:00:22
30        bridge  vni30      0a:2b:b9:d3:d7:84                       extern_learn        2 days, 07:48:09
30        bridge  vni30      2e:39:00:36:90:ba                       extern_learn        2 days, 07:48:09
4001      bridge  vniRED     44:38:39:be:ef:bb                       extern_learn        2 days, 07:47:51
4001      bridge  vniRED     44:38:39:be:ef:ff                       extern_learn        2 days, 07:48:06
4002      bridge  vniBLUE    44:38:39:be:ef:ff                       extern_learn        2 days, 07:48:08
untagged          vni10      6a:0f:31:ae:3d:7a                       self, extern_learn  2 days, 07:48:09
untagged          vni10      94:8e:1c:0d:77:93                       self, extern_learn  2 days, 07:48:09
untagged          vni10      96:8e:1c:0d:77:93                       self, extern_learn  2 days, 07:48:05
untagged          vni20      00:60:08:69:97:ef                       self, extern_learn  2 days, 07:48:09
untagged          vni20      f8:4f:db:ef:be:8b                       self, extern_learn  2 days, 07:48:09
untagged          vni20      fa:4f:db:ef:be:8b                       self, extern_learn  2 days, 07:48:05
untagged          vni30      00:60:08:69:97:ef                       self, extern_learn  00:00:22
untagged          vni30      0a:2b:b9:d3:d7:84                       self, extern_learn  2 days, 07:48:09
untagged          vni30      2e:39:00:36:90:ba                       self, extern_learn  2 days, 07:48:09
untagged          vniBLUE    44:38:39:be:ef:ff  10.10.10.63          self, extern_learn  2 days, 07:48:08
untagged          vniRED     44:38:39:be:ef:bb  10.10.10.4           self, extern_learn  2 days, 07:47:51
untagged          vniRED     44:38:39:be:ef:ff  10.10.10.63          self, extern_learn  2 days, 07:48:06
```

Verify neighbor entries are being learned on leaf01/leaf02:
```
cumulus@leaf01:mgmt:~$ net sh neighbor
Neighbor                   MAC                Interface  AF    STATE
-------------------------  -----------------  ---------  ----  ---------
169.254.0.1                ac:56:f0:f3:59:0c  swp54      IPv4  zebra
192.168.200.2              02:7a:19:45:66:48  eth0       IPv4  STALE
10.1.20.102                cc:6e:fa:8d:ff:92  vlan20     IPv4  REACHABLE
169.254.0.1                c0:99:6b:c0:e1:ca  swp52      IPv4  zebra
10.10.10.64                44:38:39:be:ef:ff  vlan4002   IPv4  zebra
192.168.200.250            44:38:39:00:01:80  eth0       IPv4  REACHABLE
10.10.10.64                44:38:39:be:ef:ff  vlan4001   IPv4  zebra
169.254.0.1                2c:f3:45:f4:6f:5f  swp53      IPv4  zebra
10.10.10.3                 44:38:39:be:ef:bb  vlan4001   IPv4  zebra
10.10.10.63                44:38:39:be:ef:ff  vlan4001   IPv4  zebra
192.168.200.1              12:72:bc:4c:e1:83  eth0       IPv4  REACHABLE
169.254.0.1                f0:08:5f:12:cc:8c  swp51      IPv4  zebra
10.10.10.4                 44:38:39:be:ef:bb  vlan4001   IPv4  zebra
10.10.10.63                44:38:39:be:ef:ff  vlan4002   IPv4  zebra
10.1.20.105                f8:4f:db:ef:be:8b  vlan20     IPv4  zebra
10.1.30.103                ea:77:bb:f1:a7:ca  vlan30     IPv4  REACHABLE
10.1.10.104                94:8e:1c:0d:77:93  vlan10     IPv4  zebra
10.1.10.101                96:65:45:6d:48:90  vlan10     IPv4  REACHABLE
fe80::2ef3:45ff:fef4:6f5f  2c:f3:45:f4:6f:5f  swp53      IPv6  REACHABLE
fe80::ae56:f0ff:fef3:590c  ac:56:f0:f3:59:0c  swp54      IPv6  REACHABLE
fe80::ce6e:faff:fe8d:ff92  cc:6e:fa:8d:ff:92  vlan20     IPv6  STALE
fe80::968e:1cff:fe0d:7793  94:8e:1c:0d:77:93  vlan10     IPv6  zebra
fe80::2c39:ff:fe36:90ba    2e:39:00:36:90:ba  vlan30     IPv6  zebra
fe80::7a:19ff:fe45:6648    02:7a:19:45:66:48  eth0       IPv6  REACHABLE
fe80::fa4f:dbff:feef:be8b  f8:4f:db:ef:be:8b  vlan20     IPv6  zebra
fe80::f208:5fff:fe12:cc8c  f0:08:5f:12:cc:8c  swp51      IPv6  REACHABLE
fe80::c299:6bff:fec0:e1ca  c0:99:6b:c0:e1:ca  swp52      IPv6  REACHABLE
fe80::9465:45ff:fe6d:4890  96:65:45:6d:48:90  vlan10     IPv6  zebra
fe80::ce6e:faff:fe8d:ff92  cc:6e:fa:8d:ff:92  vlan20-v0  IPv6  STALE
fe80::e877:bbff:fef1:a7ca  ea:77:bb:f1:a7:ca  vlan30     IPv6  zebra
```

Verify routes are learned over L3VNI for inter-VLAN routed peers:
```
cumulus@leaf01:mgmt:~$ net show route vrf RED
show ip route vrf RED
======================
Codes: K - kernel route, C - connected, S - static, R - RIP,
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, v - VNC, V - VNC-Direct, A - Babel, D - SHARP,
       F - PBR, f - OpenFabric,
       > - selected route, * - FIB route, q - queued route, r - rejected route


VRF RED:
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 02w4d09h
C * 10.1.10.0/24 [0/1024] is directly connected, vlan10-v0, 01w5d11h
C>* 10.1.10.0/24 is directly connected, vlan10, 01w5d11h
B>* 10.1.10.104/32 [20/0] via 10.10.10.3, vlan4001 onlink, weight 1, 2d07h47m
  *                       via 10.10.10.4, vlan4001 onlink, weight 1, 2d07h47m
C * 10.1.20.0/24 [0/1024] is directly connected, vlan20-v0, 01w5d11h
C>* 10.1.20.0/24 is directly connected, vlan20, 01w5d11h
B>* 10.1.20.105/32 [20/0] via 10.10.10.3, vlan4001 onlink, weight 1, 2d07h47m
  *                       via 10.10.10.4, vlan4001 onlink, weight 1, 2d07h47m
B>* 10.1.30.0/24 [20/0] via 10.10.10.63, vlan4001 onlink, weight 1, 2d07h49m
  *                     via 10.10.10.64, vlan4001 onlink, weight 1, 2d07h49m
B>* 10.1.101.4/32 [20/0] via 10.10.10.63, vlan4001 onlink, weight 1, 04:30:24



show ipv6 route vrf RED
========================
Codes: K - kernel route, C - connected, S - static, R - RIPng,
       O - OSPFv3, I - IS-IS, B - BGP, N - NHRP, T - Table,
       v - VNC, V - VNC-Direct, A - Babel, D - SHARP, F - PBR,
       f - OpenFabric,
       > - selected route, * - FIB route, q - queued route, r - rejected route


VRF RED:
K>* ::/0 [255/8192] unreachable (ICMP unreachable), 02w4d09h
C * fe80::/64 is directly connected, vlan4001, 01w5d11h
C * fe80::/64 is directly connected, vlan20-v0, 01w5d11h
C * fe80::/64 is directly connected, vlan20, 01w5d11h
C * fe80::/64 is directly connected, vlan10-v0, 01w5d11h
C>* fe80::/64 is directly connected, vlan10, 01w5d11h
K>* ff00::/8 [0/256] is directly connected, vlan4001, 02w4d09h
```

Check the neighbor table for the specific mac under ip address 10.1.20.105:
```
cumulus@leaf01:mgmt:~$ net sh neighbor 10.1.20.105
Neighbor     MAC                Interface  AF    STATE
-----------  -----------------  ---------  ----  -----
10.1.20.105  f8:4f:db:ef:be:8b  vlan20     IPv4  zebra
```

Check the BGP routing table for the MAC/IP route (mac f8:4f:db:ef:be:8b ip 10.1.20.105):
```
cumulus@leaf01:mgmt:~$ net show bgp l2vpn evpn route vni 20 mac f8:4f:db:ef:be:8b ip 10.1.20.105
BGP routing table entry for [2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105]
Paths: (8 available, best #8)
  Not advertised to any peer
  Route [2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105] VNI 20/4001
  Imported from 10.10.10.4:8:[2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105], VNI 20/4001
  65100 65104
    10.10.10.4 from spine04(swp54) (10.10.10.104)
      ESI 03:44:38:39:be:ef:bb:00:00:02
      Origin IGP, valid, external
      Extended Community: RT:65104:20 RT:65104:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:18:58 2021
  Route [2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105] VNI 20/4001
  Imported from 10.10.10.4:8:[2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105], VNI 20/4001
  65100 65104
    10.10.10.4 from spine02(swp52) (10.10.10.102)
      ESI 03:44:38:39:be:ef:bb:00:00:02
      Origin IGP, valid, external
      Extended Community: RT:65104:20 RT:65104:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:18:58 2021
  Route [2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105] VNI 20/4001
  Imported from 10.10.10.4:8:[2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105], VNI 20/4001
  65100 65104
    10.10.10.4 from spine01(swp51) (10.10.10.101)
      ESI 03:44:38:39:be:ef:bb:00:00:02
      Origin IGP, valid, external
      Extended Community: RT:65104:20 RT:65104:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:18:58 2021
  Route [2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105] VNI 20/4001
  Imported from 10.10.10.4:8:[2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105], VNI 20/4001
  65100 65104
    10.10.10.4 from spine03(swp53) (10.10.10.103)
      ESI 03:44:38:39:be:ef:bb:00:00:02
      Origin IGP, valid, external
      Extended Community: RT:65104:20 RT:65104:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:18:58 2021
  Route [2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105] VNI 20/4001
  Imported from 10.10.10.3:8:[2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105], VNI 20/4001
  65100 65103
    10.10.10.3 from spine02(swp52) (10.10.10.102)
      ESI 03:44:38:39:be:ef:bb:00:00:02
      Origin IGP, valid, external
      Extended Community: RT:65103:20 RT:65103:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:17:42 2021
  Route [2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105] VNI 20/4001
  Imported from 10.10.10.3:8:[2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105], VNI 20/4001
  65100 65103
    10.10.10.3 from spine01(swp51) (10.10.10.101)
      ESI 03:44:38:39:be:ef:bb:00:00:02
      Origin IGP, valid, external
      Extended Community: RT:65103:20 RT:65103:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:17:42 2021
  Route [2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105] VNI 20/4001
  Imported from 10.10.10.3:8:[2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105], VNI 20/4001
  65100 65103
    10.10.10.3 from spine03(swp53) (10.10.10.103)
      ESI 03:44:38:39:be:ef:bb:00:00:02
      Origin IGP, valid, external
      Extended Community: RT:65103:20 RT:65103:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:17:42 2021
  Route [2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105] VNI 20/4001
  Imported from 10.10.10.3:8:[2]:[0]:[48]:[f8:4f:db:ef:be:8b]:[32]:[10.1.20.105], VNI 20/4001
  65100 65103
    10.10.10.3 from spine04(swp54) (10.10.10.104)
      ESI 03:44:38:39:be:ef:bb:00:00:02
      Origin IGP, valid, external, bestpath-from-AS 65100, best (EVPN lower IP)
      Extended Community: RT:65103:20 RT:65103:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:17:42 2021

Displayed 8 paths for requested prefix
```

Check the neighbor table for the specific mac under ip address 10.1.10.104:
```
cumulus@leaf01:mgmt:~$ net sh neighbor 10.1.10.104
Neighbor     MAC                Interface  AF    STATE
-----------  -----------------  ---------  ----  -----
10.1.10.104  94:8e:1c:0d:77:93  vlan10     IPv4  zebra
```

Check the BGP routing table for the MAC/IP route (mac 94:8e:1c:0d:77:93 ip 10.1.10.104):
```
cumulus@leaf01:mgmt:~$ net show bgp l2vpn evpn route vni 10 mac 94:8e:1c:0d:77:93 ip 10.1.10.104
BGP routing table entry for [2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104]
Paths: (8 available, best #8)
  Not advertised to any peer
  Route [2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104] VNI 10/4001
  Imported from 10.10.10.4:9:[2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104], VNI 10/4001
  65100 65104
    10.10.10.4 from spine03(swp53) (10.10.10.103)
      ESI 03:44:38:39:be:ef:bb:00:00:01
      Origin IGP, valid, external
      Extended Community: RT:65104:10 RT:65104:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:19:06 2021
  Route [2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104] VNI 10/4001
  Imported from 10.10.10.4:9:[2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104], VNI 10/4001
  65100 65104
    10.10.10.4 from spine04(swp54) (10.10.10.104)
      ESI 03:44:38:39:be:ef:bb:00:00:01
      Origin IGP, valid, external
      Extended Community: RT:65104:10 RT:65104:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:19:06 2021
  Route [2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104] VNI 10/4001
  Imported from 10.10.10.4:9:[2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104], VNI 10/4001
  65100 65104
    10.10.10.4 from spine02(swp52) (10.10.10.102)
      ESI 03:44:38:39:be:ef:bb:00:00:01
      Origin IGP, valid, external
      Extended Community: RT:65104:10 RT:65104:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:19:06 2021
  Route [2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104] VNI 10/4001
  Imported from 10.10.10.4:9:[2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104], VNI 10/4001
  65100 65104
    10.10.10.4 from spine01(swp51) (10.10.10.101)
      ESI 03:44:38:39:be:ef:bb:00:00:01
      Origin IGP, valid, external
      Extended Community: RT:65104:10 RT:65104:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:19:06 2021
  Route [2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104] VNI 10/4001
  Imported from 10.10.10.3:9:[2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104], VNI 10/4001
  65100 65103
    10.10.10.3 from spine03(swp53) (10.10.10.103)
      ESI 03:44:38:39:be:ef:bb:00:00:01
      Origin IGP, valid, external
      Extended Community: RT:65103:10 RT:65103:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:17:44 2021
  Route [2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104] VNI 10/4001
  Imported from 10.10.10.3:9:[2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104], VNI 10/4001
  65100 65103
    10.10.10.3 from spine04(swp54) (10.10.10.104)
      ESI 03:44:38:39:be:ef:bb:00:00:01
      Origin IGP, valid, external
      Extended Community: RT:65103:10 RT:65103:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:17:44 2021
  Route [2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104] VNI 10/4001
  Imported from 10.10.10.3:9:[2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104], VNI 10/4001
  65100 65103
    10.10.10.3 from spine02(swp52) (10.10.10.102)
      ESI 03:44:38:39:be:ef:bb:00:00:01
      Origin IGP, valid, external
      Extended Community: RT:65103:10 RT:65103:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:17:44 2021
  Route [2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104] VNI 10/4001
  Imported from 10.10.10.3:9:[2]:[0]:[48]:[94:8e:1c:0d:77:93]:[32]:[10.1.10.104], VNI 10/4001
  65100 65103
    10.10.10.3 from spine01(swp51) (10.10.10.101)
      ESI 03:44:38:39:be:ef:bb:00:00:01
      Origin IGP, valid, external, bestpath-from-AS 65100, best (EVPN lower IP)
      Extended Community: RT:65103:10 RT:65103:4001 ET:8 MM:2 Rmac:44:38:39:be:ef:bb
      Last update: Fri Feb 19 17:17:44 2021

Displayed 8 paths for requested prefix
```
<!-- AIR:tour -->

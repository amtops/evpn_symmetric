<!-- AIR:tour -->
# EVPN Symmetric Inventory

This repository holds all the configurations for a best-practice deployment of the [distributed inter-subnet routing using EVPN Symmetric control plane](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/Inter-subnet-Routing/#symmetric-routing) with SVI as gateways on the leaf (ToR) switches. In this demo, we demonstrate the [VXLAN Active-active Mode](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/VXLAN-Active-Active-Mode/) configuration.

## Features

This automation repo is used to demonstrate the following features:
 * [MLAG](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-2/Multi-Chassis-Link-Aggregation-MLAG/) and [VRR](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-2/Virtual-Router-Redundancy-VRR-and-VRRP/)
 * [BGP](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-3/Border-Gateway-Protocol-BGP/) underlay fabric using [BGP unnumbered](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-50/Layer-3/Border-Gateway-Protocol-BGP/#bgp-unnumbered) interfaces
 * Management, default and custom [VRFs](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Layer-3/VRFs/Virtual-Routing-and-Forwarding-VRF/) for mgmt., underlay and overlay traffic 
 * [VXLAN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/) overlay encapsulation data plane
 * [EVPN](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-51/Network-Virtualization/Ethernet-Virtual-Private-Network-EVPN/) overlay control plane

## Demo Architecture

### IPAM

Servers are configured for access VLAN. The servers use a route for 10.0.0.0/8 via their default gateways (VRR) - 10.1.<VLAN>.1.

<table>
<thead>
<tr>
<th style="vertical-align : middle"><strong>Hostname</strong></th>
<th style="vertical-align : middle"><strong>VRF</strong></th>
<th style="vertical-align : middle"><strong>VLAN</strong></th>
<th style="vertical-align : middle"><strong>IP Address</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td>server01</td>
<td>RED</td>
<td>10</td>
<td>10.1.10.101/24</td>
</tr>
<tr>
<td>server02</td>
<td>RED</td>
<td>20</td>
<td>10.1.20.102/24</td>
</tr>
<tr>
<td>server03</td>
<td>BLUE</td>
<td>30</td>
<td>10.1.30.103/24</td>
</tr>
<tr>
<td>server04</td>
<td>RED</td>
<td>10</td>
<td>10.1.10.104/24</td>
</tr>
<tr>
<td>server05</td>
<td>RED</td>
<td>20</td>
<td>10.1.20.105/24</td>
</tr>
<tr>
<td>server06</td>
<td>BLUE</td>
<td>30</td>
<td>10.1.300.106/24</td>
</tr>
  <tr>
        <td>
        leaf01
        </td>       
    </tr>
    <tr>
        <td rowspan="2" style="vertical-align : middle">
        RED
        </td>
        <td rowspan="2" style="vertical-align : middle">
        RED
        </td>
        <td>
        BLUE
        </td>      
    </tr>
    <tr>
        <td>
        SVI-10.1.10.2/24
        </td>
        VRR-10.1.10.1/24
        </td>   
    </tr>

<tr>
        <td style="vertical-align : middle">
        <code>net add vlan &lt;number&gt; vrf &lt;name&gt;</code>
        </td>
        <td rowspan="3" style="vertical-align : middle">
        </td>
        <td rowspan="3" style="vertical-align : middle">
        In NVUE, the layer 3 VNI does not need a separate VLAN allocation.
        </td>
    </tr>
    <tr>
        <td style="vertical-align : middle">
        <code>net add vxlan &lt;name&gt; bridge access &lt;vlan-id&gt;</code>
        </td>
    </tr>
    <tr>
        <td style="vertical-align : middle">
        <code>net add vrf &lt;name&gt; vni &lt;number&gt;</code>
        </td>
    </tr>














<tr>
<td>leaf01</td>
<td>RED<br /><br />RED<br /><br />BLUE</td>
<td>10<br /><br />20<br /><br />30</td>
<td>
SVI-10.1.10.2/24<br /> VRR-10.1.10.1/24<br /> SVI-10.1.20.2/24<br /> VRR-10.1.20.1/24<br />SVI-10.1.30.2/24<br /> VRR-10.1.30.1/24<br />
</td>
</tr>
<tr>
<td>leaf02</td>
<td>RED<br /><br />RED<br /><br />BLUE</td>
<td>10<br /><br />20<br /><br />30</td>
<td>SVI-10.1.10.3/24<br />VRR-10.1.10.1/24<br />SVI-10.1.20.3/24<br />VRR-10.1.20.1/24<br />SVI-10.1.30.3/24<br />VRR-10.1.30.1/24<br />
</td>
</tr>
<tr>
<td>leaf03</td>
<td>RED<br /><br />RED<br /><br />BLUE</td>
<td>10<br /><br />20<br /><br />30</td>
<td>SVI-10.1.10.4/24<br />VRR-10.1.10.1/24<br />SVI-10.1.20.4/24<br />VRR-10.1.20.1/24<br />SVI-10.1.30.4/24<br />VRR-10.1.30.1/24<br />
</td>
</tr>
<tr>
<td>leaf04</td>
<td>RED<br /><br />RED<br /><br />BLUE</td>
<td>10<br /><br />20<br /><br />30</td>
<td>SVI-10.1.10.5/24<br />VRR-10.1.10.1/24<br />SVI-10.1.20.5/24<br />VRR-10.1.20.1/24<br />SVI-10.1.30.5/24<br />VRR-10.1.30.1/24<br />
</td>
</tr>
</tbody>
</table>













__Hostname__| __VRF__ | __VLAN__ | __IP Address__
---- | ---- | ---- | ----
| server01 | RED  | 10 | 10.1.10.101/24
| server02 | RED  | 20 | 10.1.20.102/24
| server03 | BLUE | 30 | 10.1.30.103/24
| server04 | RED  | 10 | 10.1.10.104/24
| server05 | RED  | 20 | 10.1.20.105/24
| server06 | BLUE | 30 | 10.1.300.106/24
| leaf01   | <p>RED<br /></p>RED<br /><br />BLUE | 10<br /><br />20<br /><br />30 | SVI-10.1.10.2/24<br />VRR-10.1.10.1/24<br />SVI-10.1.20.2/24<br />VRR-10.1.20.1/24<br />SVI-10.1.30.2/24<br />VRR-10.1.30.1/24<br />
| leaf02   | RED<br /><br />RED<br /><br />BLUE | 10<br /><br />20<br /><br />30 | SVI-10.1.10.3/24<br />VRR-10.1.10.1/24<br />SVI-10.1.20.3/24<br />VRR-10.1.20.1/24<br />SVI-10.1.30.3/24<br />VRR-10.1.30.1/24<br />
| leaf03   | RED<br /><br />RED<br /><br />BLUE | 10<br /><br />20<br /><br />30 | SVI-10.1.10.4/24<br />VRR-10.1.10.1/24<br />SVI-10.1.20.4/24<br />VRR-10.1.20.1/24<br />SVI-10.1.30.4/24<br />VRR-10.1.30.1/24<br />
| leaf04   | RED<br /><br />RED<br /><br />BLUE | 10<br /><br />20<br /><br />30 | SVI-10.1.10.5/24<br />VRR-10.1.10.1/24<br />SVI-10.1.20.5/24<br />VRR-10.1.20.1/24<br />SVI-10.1.30.5/24<br />VRR-10.1.30.1/24<br />


### Devices Connectivity

__Hostname__| __Local Port__ | __Remote Port__ | __Remote Device__
---- | ---- | ---- | ----
| leaf01   | swp1<br />swp2<br />swp3<br />swp49<br />swp50<br />swp51<br />swp52<br />swp53<br />swp54 | eth1(uplink)<br />eth1(uplink)<br />eth1(uplink)<br />swp49<br />swp50<br />swp1<br />swp1<br />swp1<br />swp1<br /> | server01<br />server02<br />server03<br />leaf02<br />leaf02<br />spine01<br />spine02<br />spine03<br />spine04<br /> 
| leaf02   | swp1<br />swp2<br />swp3<br />swp49<br />swp50<br />swp51<br />swp52<br />swp53<br />swp54 | eth2(uplink)<br />eth2(uplink)<br />eth2(uplink)<br />swp49<br />swp50<br />swp2<br />swp2<br />swp2<br />swp2<br /> | server01<br />server02<br />server03<br />leaf01<br />leaf01<br />spine01<br />spine02<br />spine03<br />spine04<br /> 
| leaf03   | swp1<br />swp2<br />swp3<br />swp49<br />swp50<br />swp51<br />swp52<br />swp53<br />swp54 | eth1(uplink)<br />eth1(uplink)<br />eth1(uplink)<br />swp49<br />swp50<br />swp3<br />swp3<br />swp3<br />swp3<br /> | server04<br />server05<br />server06<br />leaf04<br />leaf04<br />spine01<br />spine02<br />spine03<br />spine04<br /> 
| leaf04   | swp1<br />swp2<br />swp3<br />swp49<br />swp50<br />swp51<br />swp52<br />swp53<br />swp54 | eth2(uplink)<br />eth2(uplink)<br />eth2(uplink)<br />swp49<br />swp50<br />swp4<br />swp4<br />swp4<br />swp4<br /> | server04<br />server05<br />server06<br />leaf03<br />leaf03<br />spine01<br />spine02<br />spine03<br />spine04<br /> 
| border01 | swp1<br />swp2<br />swp3<br />swp4<br />swp49<br />swp50<br />swp51<br />swp52<br />swp53<br />swp54 | eth1<br />eth1<br />eth1<br />eth1<br />swp49<br />swp50<br />swp5<br />swp5<br />swp5<br />swp5<br /> | server07<br />server08<br />fw1<br />fw2<br />border02<br />border02<br />spine01<br />spine02<br />spine03<br />spine04<br /> 
| border02 | swp1<br />swp2<br />swp3<br />swp4<br />swp49<br />swp50<br />swp51<br />swp52<br />swp53<br />swp54 | eth2<br />eth2<br />eth2<br />eth2<br />swp49<br />swp50<br />swp6<br />swp6<br />swp6<br />swp6<br /> | server07<br />server08<br />fw1<br />fw2<br />border01<br />border01<br />spine01<br />spine02<br />spine03<br />spine04<br /> 

Note: `server07`, `server08`, `fw1` and `fw2` are connected to the border leaves but have no configuration. They exist in the topology for your convenience to try other technologies and configurations related to this type of EVPN environment. E.g. custom fw apps to route between VRFs or services running on the servers.

## Automation

### Ansible

To configure the topoloty to EVPN Symmetric demo, 
- Cumulus Linux Reference Topology has already been started and is running
- From a shell session on the oob-mgmt-server inside of the simulation

1) Clone the repo
```
ubuntu@oob-mgmt-server:~$ git clone https://gitlab.com/cumulus-consulting/goldenturtle/cumulus_ansible_modules && cd cumulus_ansible_modules
```

2) Navigate to the `evpn_nvue_demo` branch
```bash
ubuntu@oob-mgmt-server:~$ cd cumulus_ansible_modules-nvue/
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules-nvue$ git checkout evpn_nvue_demo
```

3) Test ansible
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules-nvue$ ansible pod1 -i inventories/evpn_symmetric/hosts -m ping
```
```
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules-nvue$ ansible pod1 -i inventories/evpn_symmetric/hosts -m ping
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

3) Run the ansible playbook to deploy the demo to the fabric
```bash
ubuntu@oob-mgmt-server:~/cumulus_ansible_modules-nvue$ ansible-playbook playbooks/nvue.yml -i inventories/evpn_symmetric/hosts --diff
```

### Playbook Structure

The playbooks have the following important structure:
* Variables and inventories are stored in the same directory `inventories/`
* Backup configurations are stored in `configs/`

## Network Validation

### Server to Server connectivity

As `server01`, `server02`, `server04`, `server05` are in VRF `RED` and `server03`, `server06` are in VRF `BLUE`, they cannot communicate unless any kind of VRF leaking technology used (you can use the fw for that). Thus, the connectivity tests below are realted to the same VRF traffic only.

Default servers credentials are: 
Username: `ubuntu`
Password: `nvidia` 

Log into `server01`:
```bash
ubuntu@oob-mgmt-server:~$ ssh server01
ubuntu@server01's password:
Welcome to Ubuntu 18.04.6 LTS (GNU/Linux 4.15.0-166-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Sun May 22 13:14:05 UTC 2022

  System load:  0.04              Processes:             93
  Usage of /:   24.4% of 9.29GB   Users logged in:       0
  Memory usage: 44%               IP address for eth0:   192.168.200.10
  Swap usage:   0%                IP address for uplink: 10.1.10.101

17 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

New release '20.04.4 LTS' available.
Run 'do-release-upgrade' to upgrade to it.


*** System restart required ***
#########################################################
#      You are successfully logged in to: server01      #
#########################################################
Last login: Sun May 22 12:39:42 2022 from 192.168.200.1
ubuntu@server01:~$
```

Ping `server02` to validate L2 intra-VLAN connectivity in VRF `RED`:
```bash
ubuntu@server01:~$ ping 10.1.10.104 -c 3
PING 10.1.10.104 (10.1.10.104) 56(84) bytes of data.
64 bytes from 10.1.10.104: icmp_seq=1 ttl=64 time=1.69 ms
64 bytes from 10.1.10.104: icmp_seq=2 ttl=64 time=1.47 ms
64 bytes from 10.1.10.104: icmp_seq=3 ttl=64 time=1.74 ms

--- 10.1.10.104 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 1.470/1.635/1.742/0.123 ms
```

Ping `server02` and `server05` to validate L3 inter-VLAN connectivity in VRF `RED`:
```bash
ubuntu@server01:~$ for srv in {20.102,20.105} ; do ping 10.1.${srv} -c 3; done
PING 10.1.20.102 (10.1.20.102) 56(84) bytes of data.
64 bytes from 10.1.20.102: icmp_seq=1 ttl=63 time=0.732 ms
64 bytes from 10.1.20.102: icmp_seq=2 ttl=63 time=0.696 ms
64 bytes from 10.1.20.102: icmp_seq=3 ttl=63 time=0.741 ms

--- 10.1.20.102 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2025ms
rtt min/avg/max/mdev = 0.696/0.723/0.741/0.019 ms
PING 10.1.20.105 (10.1.20.105) 56(84) bytes of data.
64 bytes from 10.1.20.105: icmp_seq=1 ttl=62 time=1.45 ms
64 bytes from 10.1.20.105: icmp_seq=2 ttl=62 time=1.49 ms
64 bytes from 10.1.20.105: icmp_seq=3 ttl=62 time=1.37 ms

--- 10.1.20.105 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 1.374/1.441/1.495/0.050 ms
```

Ping `server03` and `server06` to validate L3 inter-VLAN connectivity is not allowed between VRF:
```bash
ubuntu@server01:~$ for srv in {30.103,30.106} ; do ping 10.1.${srv} -c 3; done
PING 10.1.30.103 (10.1.30.103) 56(84) bytes of data.
From 10.1.10.2 icmp_seq=1 Destination Host Unreachable
From 10.1.10.2 icmp_seq=2 Destination Host Unreachable
From 10.1.10.2 icmp_seq=3 Destination Host Unreachable

--- 10.1.30.103 ping statistics ---
3 packets transmitted, 0 received, +3 errors, 100% packet loss, time 2047ms

PING 10.1.30.106 (10.1.30.106) 56(84) bytes of data.

--- 10.1.30.106 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2046ms
```
Login to `server03` and ping `server06` to validate L2 intra-VLAN connectivity in VRF `RED`:
```bash
ubuntu@oob-mgmt-server:~$ ssh server03
ubuntu@server03's password:
Welcome to Ubuntu 18.04.6 LTS (GNU/Linux 4.15.0-166-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Sun May 22 13:37:11 UTC 2022

  System load:  0.08              Processes:             94
  Usage of /:   24.4% of 9.29GB   Users logged in:       0
  Memory usage: 44%               IP address for eth0:   192.168.200.12
  Swap usage:   0%                IP address for uplink: 10.1.30.103


17 updates can be applied immediately.
To see these additional updates run: apt list --upgradable

New release '20.04.4 LTS' available.
Run 'do-release-upgrade' to upgrade to it.


*** System restart required ***
#########################################################
#      You are successfully logged in to: server03      #
#########################################################
Last login: Sun May 22 13:37:08 2022 from 192.168.200.1

ubuntu@server03:~$ ping 10.1.30.106 -c 3
PING 10.1.30.106 (10.1.30.106) 56(84) bytes of data.
64 bytes from 10.1.30.106: icmp_seq=1 ttl=64 time=1.56 ms
64 bytes from 10.1.30.106: icmp_seq=2 ttl=64 time=1.52 ms
64 bytes from 10.1.30.106: icmp_seq=3 ttl=64 time=1.26 ms

--- 10.1.30.106 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2003ms
rtt min/avg/max/mdev = 1.269/1.454/1.568/0.135 ms
```

### Switches Configuration

Althought Cumulus Linux 5.1 uses NVUE `configuration` commands, it has limited `show` commands. So you can still use the old NCLU `show` commands to verify configuration and present states and information. In future Cumulus releases, NCLU `show` commands will no longer be avaliable and will be replaced with the new NVUE commands.<br />
In the verification steps below, we use the combination of NVUE, Linux and NCLU commands on `leaf01` for referance.  

Login to `leaf01`:
```bash
ubuntu@oob-mgmt-server:~$ ssh cumulus@leaf01
#####################################################################################
#  Welcome to NVIDIA Cumulus VX (TM) 5.1                                            #
#  NVIDIA Cumulus VX (TM) is a community supported virtual appliance designed       #
#  for experiencing, testing and prototyping NVIDIA Cumulus' latest technology.     #
#  For any questions or technical support, visit our community site at:             #
#  https://www.nvidia.com/en-us/support                                             #
#####################################################################################
Linux leaf01 4.19.0-cl-1-amd64 #1 SMP Debian 4.19.237-1+cl5.1.0u1 (2022-05-12) x86_64
#####################################################################################
#                     You are successfully logged in to: leaf01                     #
#####################################################################################
Last login: Sun May 22 12:36:45 2022 from 192.168.200.1
cumulus@leaf01:mgmt:~$
```
Verify BGP peerings (IPv4 and EVPN AF):
```bash
cumulus@leaf01:mgmt:~$ net show bgp summary
show bgp ipv4 unicast summary
=============================
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 21
RIB entries 25, using 5000 bytes of memory
Peers 5, using 114 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt
leaf02(peerlink.4094) 4      65102     17573     17597        0    0    0 14:29:11           12       13
spine01(swp51)        4      65100     17600     17602        0    0    0 14:29:13            9       13
spine02(swp52)        4      65100     17636     17602        0    0    0 14:29:12            9       13
spine03(swp53)        4      65100     17636     17602        0    0    0 14:29:13            9       13
spine04(swp54)        4      65100     17633     17602        0    0    0 14:29:12            9       13

Total number of neighbors 5


show bgp ipv6 unicast summary
=============================
% No BGP neighbors found


show bgp l2vpn evpn summary
===========================
BGP router identifier 10.10.10.1, local AS number 65101 vrf-id 0
BGP table version 0
RIB entries 23, using 4600 bytes of memory
Peers 5, using 114 KiB of memory
Peer groups 1, using 64 bytes of memory

Neighbor              V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt
leaf02(peerlink.4094) 4      65102     17573     17597        0    0    0 14:29:11           36       57
spine01(swp51)        4      65100     17600     17602        0    0    0 14:29:13           36       57
spine02(swp52)        4      65100     17636     17602        0    0    0 14:29:12           36       57
spine03(swp53)        4      65100     17636     17602        0    0    0 14:29:13           36       57
spine04(swp54)        4      65100     17633     17602        0    0    0 14:29:12           36       57

Total number of neighbors 5
```
Verify EVPN VNI entries:
```bash
cumulus@leaf01:mgmt:~$ net show evpn vni
VNI        Type VxLAN IF              # MACs   # ARPs   # Remote VTEPs  Tenant VRF
10         L2   vxlan48               7        4        1               RED
30         L2   vxlan48               7        4        1               BLUE
20         L2   vxlan48               7        4        1               RED
4001       L3   vxlan48               1        1        n/a             RED
4002       L3   vxlan48               1        1        n/a             BLUE
```
```bash
cumulus@leaf01:mgmt:~$ net show bgp evpn vni
Advertise Gateway Macip: Disabled
Advertise SVI Macip: Disabled
Advertise All VNI flag: Enabled
BUM flooding: Head-end replication
Number of L2 VNIs: 3
Number of L3 VNIs: 2
Flags: * - Kernel
  VNI        Type RD                    Import RT                 Export RT                 Tenant VRF
* 20         L2   10.10.10.1:4          65101:20                  65101:20                 RED
* 30         L2   10.10.10.1:5          65101:30                  65101:30                 BLUE
* 10         L2   10.10.10.1:6          65101:10                  65101:10                 RED
* 4001       L3   10.10.10.1:2          65101:4001                65101:4001               RED
* 4002       L3   10.10.10.1:3          65101:4002                65101:4002               BLUE
```

Verify MAC entries are being learned on bridge `br_default`:
```bash
cumulus@leaf01:mgmt:~$ nv show bridge domain br_default mac-table
      age    bridge-domain  entry-type  interface   last-update  mac                src-vni  vlan  vni   Summary
----  -----  -------------  ----------  ----------  -----------  -----------------  -------  ----  ----  ---------------------
+ 0   274    br_default                 vxlan48     274          44:38:39:be:ef:34           4036  None  remote-dst: 10.0.1.34
+ 1   280    br_default                 vxlan48     280          46:38:39:00:00:37           10    None  remote-dst: 10.0.1.34
+ 10  51008  br_default     permanent   vxlan48     51008        7e:94:f4:1b:72:b3                 None
+ 11  280                   permanent   vxlan48     280          00:00:00:00:00:00  20             None  remote-dst: 10.0.1.34
+ 12  12     br_default                 bond2       280          46:38:39:00:00:2b           20
+ 13  19     br_default                 bond2       280          46:38:39:00:00:29           20
+ 14  58     br_default                 bond2       280          44:38:39:00:00:2b           20
+ 15  51008  br_default     permanent   bond2       51008        44:38:39:00:00:2a
+ 16  12     br_default                 bond3       280          46:38:39:00:00:33           30
+ 17  22     br_default                 bond3       280          46:38:39:00:00:31           30
+ 18  45     br_default                 bond3       280          44:38:39:00:00:33           30
+ 19  51008  br_default     permanent   bond3       51008        44:38:39:00:00:32
+ 2   280    br_default                 vxlan48     280          46:38:39:00:00:35           10    None  remote-dst: 10.0.1.34
+ 20  51000  br_default     static      peerlink    45           44:38:39:00:00:0a           30
+ 21  51008  br_default     permanent   peerlink    51008        44:38:39:00:00:01
+ 22  83     br_default                 bond1       280          44:38:39:00:00:2d           10
+ 23  12     br_default                 bond1       280          46:38:39:00:00:2d           10
+ 24  20     br_default                 bond1       280          46:38:39:00:00:2f           10
+ 25  51008  br_default     permanent   bond1       51008        44:38:39:00:00:30
+ 26                        permanent   br_default               00:00:00:00:00:10
+ 27                        permanent   br_default               00:00:00:00:00:20
+ 28                        permanent   br_default               44:38:39:be:ef:12
+ 29                        permanent   br_default               00:00:00:00:00:30
+ 3   280    br_default                 vxlan48     280          44:38:39:00:00:37           10    None  remote-dst: 10.0.1.34
+ 30  51007  br_default     permanent   br_default  51007        44:38:39:00:00:0a           4036
+ 4   280    br_default                 vxlan48     280          46:38:39:00:00:3f           30    None  remote-dst: 10.0.1.34
+ 5   280    br_default                 vxlan48     280          46:38:39:00:00:3d           30    None  remote-dst: 10.0.1.34
+ 6   280    br_default                 vxlan48     280          44:38:39:00:00:3f           30    None  remote-dst: 10.0.1.34
+ 7   280    br_default                 vxlan48     280          46:38:39:00:00:3b           20    None  remote-dst: 10.0.1.34
+ 8   280    br_default                 vxlan48     280          46:38:39:00:00:39           20    None  remote-dst: 10.0.1.34
+ 9   280    br_default                 vxlan48     280          44:38:39:00:00:3b           20    None  remote-dst: 10.0.1.34
```

Verify neighbor (ARP) entries are being learned (you can also use `arp -n` command as well):
```bash
cumulus@leaf01:mgmt:~$ ip neigh show
10.1.10.104 dev vlan10 lladdr 44:38:39:00:00:37 extern_learn  NOARP proto zebra
10.0.1.34 dev vlan4024_l3 lladdr 44:38:39:be:ef:34 extern_learn  NOARP proto zebra
192.168.200.22 dev eth0 lladdr 44:38:39:00:00:65 STALE
10.1.10.101 dev vlan10 lladdr 44:38:39:00:00:2d REACHABLE
169.254.0.1 dev swp51 lladdr 44:38:39:00:00:0a PERMANENT proto zebra
10.1.30.3 dev vlan30 lladdr 44:38:39:00:00:0a PERMANENT
169.254.0.1 dev swp52 lladdr 44:38:39:00:00:0c PERMANENT proto zebra
192.168.200.1 dev eth0 lladdr 44:38:39:00:00:66 REACHABLE
169.254.0.1 dev peerlink.4094 lladdr 44:38:39:00:00:02 PERMANENT proto zebra
10.1.10.3 dev vlan10 lladdr 44:38:39:00:00:0a PERMANENT
169.254.0.1 dev swp54 lladdr 44:38:39:00:00:10 PERMANENT proto zebra
10.1.30.103 dev vlan30 lladdr 44:38:39:00:00:33 REACHABLE
10.1.20.102 dev vlan20 lladdr 44:38:39:00:00:2b REACHABLE
10.1.20.102 dev vlan20-v0 lladdr 44:38:39:00:00:2b STALE
10.0.1.34 dev vlan4036_l3 lladdr 44:38:39:be:ef:34 extern_learn  NOARP proto zebra
169.254.0.1 dev swp53 lladdr 44:38:39:00:00:0e PERMANENT proto zebra
10.1.20.105 dev vlan20 lladdr 44:38:39:00:00:3b extern_learn  NOARP proto zebra
10.0.1.34 dev vxlan48 lladdr 44:38:39:be:ef:34 extern_learn  NOARP proto zebra
10.1.20.3 dev vlan20 lladdr 44:38:39:00:00:0a PERMANENT
10.1.10.101 dev vlan10-v0 lladdr 44:38:39:00:00:2d STALE
192.168.200.250 dev eth0 lladdr 44:38:39:00:00:90 REACHABLE
10.1.30.106 dev vlan30 lladdr 44:38:39:00:00:3f extern_learn  NOARP proto zebra
```

Verify routes are learned over L3VNI for inter-VLAN routed peers:
```bash
cumulus@leaf01:mgmt:~$ net show route vrf RED
show ip route vrf RED
======================
Codes: K - kernel route, C - connected, S - static, R - RIP,
       O - OSPF, I - IS-IS, B - BGP, E - EIGRP, N - NHRP,
       T - Table, v - VNC, V - VNC-Direct, A - Babel, D - SHARP,
       F - PBR, f - OpenFabric, Z - FRR,
       > - selected route, * - FIB route, q - queued, r - rejected, b - backup
       t - trapped, o - offload failure

VRF RED:
K>* 0.0.0.0/0 [255/8192] unreachable (ICMP unreachable), 14:18:51
C * 10.1.10.0/24 [0/1024] is directly connected, vlan10-v0, 00:13:17
C>* 10.1.10.0/24 is directly connected, vlan10, 00:13:17
B>* 10.1.10.104/32 [20/0] via 10.0.1.34, vlan4024_l3 onlink, weight 1, 00:13:17
C * 10.1.20.0/24 [0/1024] is directly connected, vlan20-v0, 00:13:17
C>* 10.1.20.0/24 is directly connected, vlan20, 00:13:17
B>* 10.1.20.105/32 [20/0] via 10.0.1.34, vlan4024_l3 onlink, weight 1, 00:13:17
```

Verify that MAC address of gateway is being populated into EVPN:
```bash
cumulus@leaf01:mgmt:~$ net show bgp l2vpn evpn route
BGP table version is 58, local router ID is 10.10.10.1
Status codes: s suppressed, d damped, h history, * valid, > best, i - internal
Origin codes: i - IGP, e - EGP, ? - incomplete
EVPN type-1 prefix: [1]:[ESI]:[EthTag]:[IPlen]:[VTEP-IP]:[Frag-id]
EVPN type-2 prefix: [2]:[EthTag]:[MAClen]:[MAC]:[IPlen]:[IP]
EVPN type-3 prefix: [3]:[EthTag]:[IPlen]:[OrigIP]
EVPN type-4 prefix: [4]:[ESI]:[IPlen]:[OrigIP]
EVPN type-5 prefix: [5]:[EthTag]:[IPlen]:[IP]

   Network          Next Hop            Metric LocPrf Weight Path
                    Extended Community
...
...
Route Distinguisher: 10.10.10.3:4
...
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.3:4
                    10.0.1.34 (leaf02)
                                                           0 65102 65100 65103 i
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.3:4
                    10.0.1.34 (spine04)
                                                           0 65100 65103 i
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.3:4
                    10.0.1.34 (spine02)
                                                           0 65100 65103 i
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.3:4
                    10.0.1.34 (spine03)
                                                           0 65100 65103 i
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*> [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.3:4
                    10.0.1.34 (spine01)
                                                           0 65100 65103 i
                    RT:65103:20 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
...
Route Distinguisher: 10.10.10.3:5
...
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.3:5
                    10.0.1.34 (leaf02)
                                                           0 65102 65100 65103 i
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:be:ef:34
*> [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.3:5
                    10.0.1.34 (spine01)
                                                           0 65100 65103 i
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.3:5
                    10.0.1.34 (spine03)
                                                           0 65100 65103 i
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.3:5
                    10.0.1.34 (spine04)
                                                           0 65100 65103 i
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.3:5
                    10.0.1.34 (spine02)
                                                           0 65100 65103 i
                    RT:65103:30 RT:65103:4002 ET:8 Rmac:44:38:39:be:ef:34
...
Route Distinguisher: 10.10.10.3:6
....
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.3:6
                    10.0.1.34 (leaf02)
                                                           0 65102 65100 65103 i
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.3:6
                    10.0.1.34 (spine04)
                                                           0 65100 65103 i
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.3:6
                    10.0.1.34 (spine02)
                                                           0 65100 65103 i
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.3:6
                    10.0.1.34 (spine03)
                                                           0 65100 65103 i
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
*> [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.3:6
                    10.0.1.34 (spine01)
                                                           0 65100 65103 i
                    RT:65103:10 RT:65103:4001 ET:8 Rmac:44:38:39:be:ef:34
...
Route Distinguisher: 10.10.10.4:4
...
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.4:4
                    10.0.1.34 (leaf02)
                                                           0 65102 65100 65104 i
                    RT:65104:20 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.4:4
                    10.0.1.34 (spine04)
                                                           0 65100 65104 i
                    RT:65104:20 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.4:4
                    10.0.1.34 (spine02)
                                                           0 65100 65104 i
                    RT:65104:20 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.4:4
                    10.0.1.34 (spine03)
                                                           0 65100 65104 i
                    RT:65104:20 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*> [2]:[0]:[48]:[44:38:39:00:00:3b]:[32]:[10.1.20.105] RD 10.10.10.4:4
                    10.0.1.34 (spine01)
                                                           0 65100 65104 i
                    RT:65104:20 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
...
Route Distinguisher: 10.10.10.4:5
...
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.4:5
                    10.0.1.34 (leaf02)
                                                           0 65102 65100 65104 i
                    RT:65104:30 RT:65104:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.4:5
                    10.0.1.34 (spine04)
                                                           0 65100 65104 i
                    RT:65104:30 RT:65104:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.4:5
                    10.0.1.34 (spine02)
                                                           0 65100 65104 i
                    RT:65104:30 RT:65104:4002 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.4:5
                    10.0.1.34 (spine03)
                                                           0 65100 65104 i
                    RT:65104:30 RT:65104:4002 ET:8 Rmac:44:38:39:be:ef:34
*> [2]:[0]:[48]:[44:38:39:00:00:3f]:[32]:[10.1.30.106] RD 10.10.10.4:5
                    10.0.1.34 (spine01)
                                                           0 65100 65104 i
                    RT:65104:30 RT:65104:4002 ET:8 Rmac:44:38:39:be:ef:34
...
Route Distinguisher: 10.10.10.4:6
...
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.4:6
                    10.0.1.34 (leaf02)
                                                           0 65102 65100 65104 i
                    RT:65104:10 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.4:6
                    10.0.1.34 (spine04)
                                                           0 65100 65104 i
                    RT:65104:10 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.4:6
                    10.0.1.34 (spine02)
                                                           0 65100 65104 i
                    RT:65104:10 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*  [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.4:6
                    10.0.1.34 (spine03)
                                                           0 65100 65104 i
                    RT:65104:10 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
*> [2]:[0]:[48]:[44:38:39:00:00:37]:[32]:[10.1.10.104] RD 10.10.10.4:6
                    10.0.1.34 (spine01)
                                                           0 65100 65104 i
                    RT:65104:10 RT:65104:4001 ET:8 Rmac:44:38:39:be:ef:34
...
```
<!-- AIR:tour -->

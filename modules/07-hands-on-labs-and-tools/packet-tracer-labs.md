# 🧪 Module 07: Cisco Packet Tracer Hands-On Labs

---

## 🏗️ Lab 01: VLANs, 802.1Q Trunking & Access Ports

### Topology:
* 1x Cisco 2960 Switch (`Switch1`)
* 4x PCs:
  - PC0 & PC1: Engineering (VLAN 10: `192.168.10.0/24`)
  - PC2 & PC3: Finance (VLAN 20: `192.168.20.0/24`)

### Switch Configuration Commands:
```cisco
Switch> enable
Switch# configure terminal
Switch(config)# hostname SW1

! Create VLANs
SW1(config)# vlan 10
SW1(config-vlan)# name Engineering
SW1(config-vlan)# vlan 20
SW1(config-vlan)# name Finance
SW1(config-vlan)# exit

! Assign Access Ports to VLAN 10
SW1(config)# interface range FastEthernet0/1 - 2
SW1(config-if-range)# switchport mode access
SW1(config-if-range)# switchport access vlan 10
SW1(config-if-range)# exit

! Assign Access Ports to VLAN 20
SW1(config)# interface range FastEthernet0/3 - 4
SW1(config-if-range)# switchport mode access
SW1(config-if-range)# switchport access vlan 20
SW1(config-if-range)# exit
```

---

## 🏗️ Lab 02: Inter-VLAN Routing (Router-on-a-Stick)

### Topology:
* Connect `Switch1` (GigabitEthernet0/1) to `Router1` (GigabitEthernet0/0).

### Switch Trunking Setup:
```cisco
SW1(config)# interface GigabitEthernet0/1
SW1(config-if)# switchport mode trunk
SW1(config-if)# switchport trunk native vlan 99
```

### Router Subinterface Setup:
```cisco
Router> enable
Router# configure terminal
Router(config)# hostname R1

! Physical interface brought UP with NO IP address
Router(config)# interface GigabitEthernet0/0
Router(config-if)# no shutdown
Router(config-if)# exit

! Subinterface for VLAN 10 (Engineering Gateway)
Router(config)# interface GigabitEthernet0/0.10
Router(config-subif)# encapsulation dot1Q 10
Router(config-subif)# ip address 192.168.10.1 255.255.255.0
Router(config-subif)# exit

! Subinterface for VLAN 20 (Finance Gateway)
Router(config)# interface GigabitEthernet0/0.20
Router(config-subif)# encapsulation dot1Q 20
Router(config-subif)# ip address 192.168.20.1 255.255.255.0
Router(config-subif)# exit
```

---

## 🏗️ Lab 03: Single-Area OSPFv2 Dynamic Routing

### Router 1 (R1) Configuration:
```cisco
R1(config)# router ospf 1
R1(config-router)# router-id 1.1.1.1
! Advertise connected networks into Backbone Area 0 using Wildcard Mask!
R1(config-router)# network 192.168.10.0 0.0.0.255 area 0
R1(config-router)# network 10.0.0.0 0.0.0.3 area 0
R1(config-router)# passive-interface GigabitEthernet0/0.10  ! Don't send OSPF hellos to user LAN
```

### Verification Commands:
* `show ip ospf neighbor`: Must show state **FULL/BDR** or **FULL/DR**.
* `show ip route ospf`: Shows learned routes with code `O`.
* `show ip protocols`: Displays Router ID, areas, and metric costs.

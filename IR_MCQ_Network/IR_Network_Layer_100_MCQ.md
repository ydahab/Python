# Information Retrieval: 100 Multiple-Choice Questions
## Network Layer: Data Plane

Level 2: Understand: 25 · Level 3: Apply: 25 · Level 4: Analyze: 25 · Level 5: Evaluate: 25 · Total 100

Question 1 — Bloom’s Level: Level 2: Understand
What does the sending host’s network layer do with a transport segment?
A. It splits the segment into frames and sends them straight to the physical layer
B. It delivers the segment directly to the application process
C. It adds routing tables to the segment before sending it on
D. It encapsulates the segment into a datagram and passes it to the link layer
Answer: D. It encapsulates the segment into a datagram and passes it to the link layer
Explanation: Slide 4: the sender encapsulates segments into datagrams and passes them to the link layer; the receiver delivers segments to the transport layer.

Question 2 — Bloom’s Level: Level 2: Understand
What does a router do with the IP datagrams that pass through it?
A. It rebuilds each segment and gives it to the transport layer
B. It examines header fields and moves datagrams from input to output ports
C. It stores each datagram until the sender asks for it again
D. It rewrites the application data before forwarding the datagram
Answer: B. It examines header fields and moves datagrams from input to output ports
Explanation: Slide 4: routers examine header fields in all IP datagrams passing through and move datagrams from input ports to output ports along the end-end path.

Question 3 — Bloom’s Level: Level 2: Understand
Using the “taking a trip” analogy, what does forwarding correspond to?
A. Planning the whole trip from the source to the destination
B. Choosing which city to travel to
C. Building the road between the two cities
D. Getting through a single interchange along the trip
Answer: D. Getting through a single interchange along the trip
Explanation: Slide 5: forwarding is the process of getting through a single interchange; routing is the process of planning the trip from source to destination.

Question 4 — Bloom’s Level: Level 2: Understand
What are the two control-plane approaches named in the slides?
A. Routing algorithms in routers, and SDN in remote servers
B. Hardware switching fabrics and software queue managers in each router
C. Destination-based forwarding and priority scheduling at the ports
D. Per-flow forwarding at hosts and per-packet encryption in routers
Answer: A. Routing algorithms in routers, and SDN in remote servers
Explanation: Slide 6: two control-plane approaches: traditional routing algorithms implemented in routers, and SDN implemented in (remote) servers.

Question 5 — Bloom’s Level: Level 2: Understand
In the SDN control plane, what does the remote controller do?
A. It forwards every single datagram itself for the routers
B. It assigns IP addresses to the hosts using DHCP messages only
C. It computes forwarding tables and installs them in routers
D. It replaces the switching fabric inside each of the routers
Answer: C. It computes forwarding tables and installs them in routers
Explanation: Slide 8: the remote controller computes and installs forwarding tables in routers.

Question 6 — Bloom’s Level: Level 2: Understand
What does the Internet “best effort” service model guarantee?
A. Delivery of every datagram but in no particular order
B. In-order delivery but no guarantee on delay
C. No guarantee of delivery, timing, order or bandwidth
D. A guaranteed minimum bandwidth for each flow
Answer: C. No guarantee of delivery, timing, order or bandwidth
Explanation: Slide 10: best effort gives no guarantees on successful delivery, timing or order of delivery, or bandwidth available to the end-end flow.

Question 7 — Bloom’s Level: Level 2: Understand
Which reason do the slides give for the success of the best-effort service model?
A. It provides a guaranteed delay for all real-time applications
B. Its simple mechanism allowed wide deployment of the Internet
C. It requires every router to keep per-flow state for each user
D. It gives priority to the applications whose owners pay more
Answer: B. Its simple mechanism allowed wide deployment of the Internet
Explanation: Slide 12: simplicity of mechanism has allowed the Internet to be widely deployed and adopted.

Question 8 — Bloom’s Level: Level 2: Understand
How do the time scales of the router’s forwarding data plane and control plane compare?
A. Forwarding (software): milliseconds; control plane (hardware): nanoseconds
B. Both are in hardware, so both operate in the nanosecond range
C. Forwarding (hardware): nanoseconds; control plane (software): milliseconds
D. Both are in software, so both operate in the millisecond range
Answer: C. Forwarding (hardware): nanoseconds; control plane (software): milliseconds
Explanation: Slide 14: the forwarding data plane (hardware) operates in a nanosecond time frame; routing and management (software) operate in a millisecond time frame.

Question 9 — Bloom’s Level: Level 2: Understand
What happens in decentralized switching at an input port?
A. The routing processor chooses the output port for every datagram that arrives
B. Header values are used to look up the output port in the input port’s forwarding table
C. The datagram is copied to a central memory first and then looked up there
D. Every arriving datagram is sent out of all of the router’s output ports
Answer: B. Header values are used to look up the output port in the input port’s forwarding table
Explanation: Slide 16: decentralized switching uses header field values to look up the output port using the forwarding table in input port memory (match plus action).

Question 10 — Bloom’s Level: Level 2: Understand
What is the difference between destination-based and generalized forwarding?
A. Destination-based uses any header field; generalized uses only the destination IP
B. Destination-based works only at hosts, and generalized works only at routers
C. Destination-based always drops packets, and generalized only forwards them
D. Destination-based uses only the destination IP; generalized can use any header fields
Answer: D. Destination-based uses only the destination IP; generalized can use any header fields
Explanation: Slide 17: destination-based forwarding uses only the destination IP address (traditional); generalized forwarding uses any set of header field values.

Question 11 — Bloom’s Level: Level 2: Understand
What rule does longest prefix matching follow?
A. Use the first entry in the table, whatever its prefix length may be
B. Use the shortest address prefix that matches the destination address
C. Use the longest address prefix that matches the destination address
D. Use the entry whose link interface number is the largest in the table
Answer: C. Use the longest address prefix that matches the destination address
Explanation: Slide 19: when looking for a forwarding table entry for a given destination address, use the longest address prefix that matches the destination address.

Question 12 — Bloom’s Level: Level 2: Understand
Why are TCAMs used for longest prefix matching?
A. They store the whole table on the routing processor’s own disk
B. They compress the table by removing all of the longest prefixes
C. They search the entries one by one while keeping up with line speed
D. They find an address in one clock cycle, whatever the table size
Answer: D. They find an address in one clock cycle, whatever the table size
Explanation: Slide 23: with a ternary content addressable memory you present an address and retrieve it in one clock cycle, regardless of table size.

Question 13 — Bloom’s Level: Level 2: Understand
What is the switching rate of a router?
A. The rate at which the routing algorithm recomputes all paths
B. The rate at which new hosts join the network and get addresses
C. The rate at which a link layer frame is built at each of the hosts
D. The rate at which packets move from inputs to outputs
Answer: D. The rate at which packets move from inputs to outputs
Explanation: Slide 24: switching rate is the rate at which packets can be transferred from inputs to outputs, often measured as a multiple of the input/output line rate.

Question 14 — Bloom’s Level: Level 2: Understand
Why is the speed of memory-based switching limited?
A. By the number of output ports that the router has available
B. By memory bandwidth, as each datagram crosses the bus twice
C. By the length of the IP header alone, as it is copied each time
D. By the speed of the line termination at the sending host only
Answer: B. By memory bandwidth, as each datagram crosses the bus twice
Explanation: Slide 26: first-generation routers copy the packet to system memory; speed is limited by memory bandwidth (2 bus crossings per datagram).

Question 15 — Bloom’s Level: Level 2: Understand
What is head-of-the-line (HOL) blocking?
A. A datagram is dropped because its time to live has already expired
B. A datagram has to wait until a DHCP lease has been renewed
C. A datagram at the front of a queue holds back the ones behind it
D. A queue is emptied completely because the output link is idle
Answer: C. A datagram at the front of a queue holds back the ones behind it
Explanation: Slide 30: HOL blocking: the queued datagram at the front of the queue prevents others in the queue from moving forward.

Question 16 — Bloom’s Level: Level 2: Understand
Why is buffering needed at an output port?
A. The link layer can transmit no more than one frame each second
B. Datagrams can arrive from the fabric faster than the link can send
C. Datagrams must wait while their header checksum is being verified
D. The routing processor needs extra time to compute new routes
Answer: B. Datagrams can arrive from the fabric faster than the link can send
Explanation: Slide 31: buffering is required when datagrams arrive from the fabric faster than the link transmission rate.

Question 17 — Bloom’s Level: Level 2: Understand
What does tail drop mean?
A. The arriving packet is dropped when buffers are full
B. The packet at the head of the queue is dropped first
C. The packet with the lowest priority is removed
D. All packets in the queue are dropped
Answer: A. The arriving packet is dropped when buffers are full
Explanation: Slide 34: tail drop: drop the arriving packet.

Question 18 — Bloom’s Level: Level 2: Understand
How does Round Robin (RR) scheduling serve the class queues?
A. It cycles through the class queues, sending one packet from each in turn
B. It always sends from the busiest class queue first of all
C. It sends packets from the highest priority queue only until empty
D. It sends packets in the order in which the classes were created
Answer: A. It cycles through the class queues, sending one packet from each in turn
Explanation: Slide 37: the server cyclically, repeatedly scans class queues, sending one complete packet from each class (if available) in turn.

Question 19 — Bloom’s Level: Level 2: Understand
Which two mechanisms does the slide name as the technical side of network neutrality?
A. Packet scheduling and buffer management
B. Fragmentation and reassembly
C. Address translation and tunneling
D. Hierarchical addressing and route aggregation
Answer: A. Packet scheduling and buffer management
Explanation: Slide 39: technical: how an ISP should share/allocate its resources; packet scheduling and buffer management are the mechanisms.

Question 20 — Bloom’s Level: Level 2: Understand
What is the role of the time to live (TTL) field in the IP datagram?
A. It holds the total length of the datagram, counted in bytes
B. It identifies the upper-layer protocol, such as TCP or UDP
C. It holds the remaining maximum hops, decremented at each router
D. It marks the position of a fragment inside the original datagram
Answer: C. It holds the remaining maximum hops, decremented at each router
Explanation: Slide 44: TTL = remaining max hops, decremented at each router.

Question 21 — Bloom’s Level: Level 2: Understand
What is an IP address, according to the slides?
A. A 32-bit identifier for each host or router interface
B. A 32-bit identifier that is given only to each of the routers
C. A 48-bit identifier that is given only to each of the hosts
D. A 128-bit identifier that is given to each IPv4 interface
Answer: A. A 32-bit identifier for each host or router interface
Explanation: Slide 45: an IP address is a 32-bit identifier associated with each host or router interface.

Question 22 — Bloom’s Level: Level 2: Understand
What is a subnet?
A. Interfaces that can reach each other without an intervening router
B. A group of routers that all share the very same routing table
C. A set of hosts that all use one common application protocol
D. A range of port numbers that is used by one single host only
Answer: A. Interfaces that can reach each other without an intervening router
Explanation: Slide 48: a subnet is device interfaces that can physically reach each other without passing through an intervening router.

Question 23 — Bloom’s Level: Level 2: Understand
In CIDR notation a.b.c.d/x, what does x represent?
A. The number of hosts that can be placed in the subnet
B. The number of routers found on the path to the destination
C. The number of bits in the host part of the same address
D. The number of bits in the subnet part of the address
Answer: D. The number of bits in the subnet part of the address
Explanation: Slide 51: CIDR address format a.b.c.d/x, where x is the number of bits in the subnet portion of the address.

Question 24 — Bloom’s Level: Level 2: Understand
What is the goal of DHCP?
A. A host permanently keeps the very same address in every network
B. A host dynamically gets an IP address from a server when it joins
C. A router discovers the path that leads to the destination host
D. A server translates the names of hosts into their IP addresses
Answer: B. A host dynamically gets an IP address from a server when it joins
Explanation: Slide 53: goal: the host dynamically obtains an IP address from a network server when it joins; it can renew its lease and addresses can be reused.

Question 25 — Bloom’s Level: Level 2: Understand
What does NAT mean for the outside world, according to the slides?
A. Every local device has its own separate public IPv4 address
B. The local network has no IP address assigned to it at all
C. The outside world sees only the private local addresses
D. All local devices share just one IPv4 address
Answer: D. All local devices share just one IPv4 address
Explanation: Slide 65: NAT: all devices in the local network share just one IPv4 address as far as the outside world is concerned.

Question 26 — Bloom’s Level: Level 3: Apply
Using the forwarding table on the longest-prefix-matching slide (prefix 11001000 00010111 00010 → 0; 11001000 00010111 00011000 → 1; 11001000 00010111 00011 → 2; otherwise → 3), which interface does destination 11001000 00010111 00011000 10101010 use?
A. Interface 0
B. Interface 1
C. Interface 2
D. Interface 3
Answer: B. Interface 1
Explanation: Slide 19: the destination matches both the 00011000 prefix and the shorter 00011 prefix; the longest match gives interface 1.

Question 27 — Bloom’s Level: Level 3: Apply
Using the same table, a datagram has destination 11001000 00010111 00100000 00000001. Which interface does it use?
A. Interface 0
B. Interface 1
C. Interface 2
D. Interface 3
Answer: D. Interface 3
Explanation: Slide 19: it matches none of the listed prefixes, so the “otherwise” entry applies, interface 3.

Question 28 — Bloom’s Level: Level 3: Apply
Using the same table, which interface does destination 11001000 00010111 00010110 10100001 use?
A. Interface 0
B. Interface 1
C. Interface 2
D. Interface 3
Answer: A. Interface 0
Explanation: Slide 20: the address starts with 11001000 00010111 00010, which matches only the first prefix, so it goes to interface 0.

Question 29 — Bloom’s Level: Level 3: Apply
A router has N = 8 input ports and N output ports, each with line rate R = 10 Gbps. What switching rate is desirable?
A. 10 Gbps
B. 40 Gbps
C. 80 Gbps
D. 100 Gbps
Answer: C. 80 Gbps
Explanation: Slide 24: with N inputs, a switching rate N times the line rate (NR) is desirable. Steps: 8 × 10 Gbps = 80 Gbps.

Question 30 — Bloom’s Level: Level 3: Apply
Using the RFC 3439 rule of thumb (average buffering = typical RTT × link capacity C), how much buffering suits a 1 Gbps link with a 250 msec RTT?
A. 25 Mbit
B. 250 Mbit
C. 2.5 Gbit
D. 25 Gbit
Answer: B. 250 Mbit
Explanation: Slide 33: buffering = RTT × C. Steps: 0.25 s × 10^9 bit/s = 2.5 × 10^8 bit = 250 Mbit (the slide’s 10 Gbps example gives 2.5 Gbit).

Question 31 — Bloom’s Level: Level 3: Apply
A priority scheduler has high-priority packets H1 and H2 and low-priority packet L1 waiting, and L1 arrived first. In what order are they sent next?
A. L1, H1, H2
B. H1, L1, H2
C. H1, H2, L1
D. H2, H1, L1
Answer: C. H1, H2, L1
Explanation: Slide 36: send the packet from the highest priority queue that has buffered packets, FCFS within a class; so H1, H2 and then L1.

Question 32 — Bloom’s Level: Level 3: Apply
A round robin server has class A with packets A1, A2, class B with B1, and class C with C1, C2, all waiting. What is the transmission order?
A. A1, A2, B1, C1, C2
B. A1, B1, C1, A2, C2
C. C1, C2, B1, A1, A2
D. A1, B1, A2, C1, C2
Answer: B. A1, B1, C1, A2, C2
Explanation: Slide 37: round robin sends one complete packet from each class in turn, skipping empty ones. Steps: A1, B1, C1, then A2, (B empty), C2.

Question 33 — Bloom’s Level: Level 3: Apply
In weighted fair queueing, three classes have weights w1 = 1, w2 = 2 and w3 = 5. In each cycle, what share of the service does class 2 get?
A. 1/8
B. 2/8, or one quarter
C. 2/5
D. 2/3
Answer: B. 2/8, or one quarter
Explanation: Slide 38: each class i gets wi / Σj wj of the service. Steps: 2 / (1 + 2 + 5) = 2/8 = 1/4.

Question 34 — Bloom’s Level: Level 3: Apply
A TCP datagram has the IP header and TCP header with no options. How many bytes of overhead do they add together, before any app-layer overhead?
A. 20 bytes
B. 40 bytes
C. 60 bytes
D. 1500 bytes
Answer: B. 40 bytes
Explanation: Slide 44: 20 bytes of IP + 20 bytes of TCP = 40 bytes plus app layer overhead.

Question 35 — Bloom’s Level: Level 3: Apply
Interface 223.1.3.27 belongs to which /24 subnet in the slide’s example?
A. 223.1.1.0/24
B. 223.1.2.0/24
C. 223.1.3.0/24
D. 223.1.27.0/24
Answer: C. 223.1.3.0/24
Explanation: Slide 49: with subnet mask /24 the high-order 24 bits are the subnet part, so 223.1.3.27 is in subnet 223.1.3.0/24.

Question 36 — Bloom’s Level: Level 3: Apply
In the prefix 200.23.16.0/23, how many bits form the host part?
A. 9 bits
B. 16 bits
C. 23 bits
D. 24 bits
Answer: A. 9 bits
Explanation: Slide 51: /23 means 23 bits are the subnet part, so 32 − 23 = 9 bits remain for the host part.

Question 37 — Bloom’s Level: Level 3: Apply
A client already remembers a previously allocated address and wants to reuse it. Which DHCP steps can it skip?
A. The DHCP discover and DHCP offer
B. The DHCP request and DHCP ACK
C. The DHCP offer and DHCP ACK
D. None; all four messages are always required
Answer: A. The DHCP discover and DHCP offer
Explanation: Slide 55: the first two steps (discover and offer) can be skipped if a client remembers and wishes to reuse a previously allocated address.

Question 38 — Bloom’s Level: Level 3: Apply
A laptop joins a network and sends a DHCP discover. What source and destination does that message use?
A. Source 223.1.2.5, port 67; destination 255.255.255.255, port 68
B. Source 0.0.0.0, port 68; destination 255.255.255.255, port 67
C. Source 0.0.0.0, port 67; destination 223.1.2.5, port 68
D. Source 255.255.255.255, port 68; destination 0.0.0.0, port 67
Answer: B. Source 0.0.0.0, port 68; destination 255.255.255.255, port 67
Explanation: Slide 55: DHCP discover: src 0.0.0.0, 68; dest 255.255.255.255, 67.

Question 39 — Bloom’s Level: Level 3: Apply
A DHCP client needs the address of its first-hop router, its subnet mask and its DNS server. What supplies them?
A. Only the NAT translation table kept by the home router
B. The DHCP server, besides the client’s IP address
C. Only a hard-coded configuration file stored on the client
D. The IPv6 flow label field carried inside each datagram
Answer: B. The DHCP server, besides the client’s IP address
Explanation: Slide 56: DHCP can return more than the IP address: the first-hop router address, the name and IP address of the DNS server, and the network mask.

Question 40 — Bloom’s Level: Level 3: Apply
An ISP owns 200.23.16.0/20 and gives each organization a /23 block. How many /23 blocks can it allocate?
A. 2 blocks
B. 4 blocks
C. 8 blocks
D. 16 blocks
Answer: C. 8 blocks
Explanation: Slide 59: the ISP can allocate its space in 8 blocks. Steps: 23 − 20 = 3 extra bits, 2^3 = 8.

Question 41 — Bloom’s Level: Level 3: Apply
Following the pattern of the ISP’s allocation (Organization 0: 200.23.16.0/23, 1: 200.23.18.0/23, 2: 200.23.20.0/23), which block goes to Organization 3?
A. 200.23.19.0/23
B. 200.23.21.0/23
C. 200.23.22.0/23
D. 200.23.24.0/23
Answer: C. 200.23.22.0/23
Explanation: Slide 59: each /23 block advances by 2 in the third byte (16, 18, 20), so Organization 3 gets 200.23.22.0/23.

Question 42 — Bloom’s Level: Level 3: Apply
Which of these addresses lies in the private space that can be used only in a local network?
A. 138.76.29.7
B. 128.119.40.186
C. 199.31.0.1
D. 10.0.0.2
Answer: D. 10.0.0.2
Explanation: Slide 66: private IP address space prefixes are 10/8, 172.16/12 and 192.168/16; 10.0.0.2 lies in 10/8 (138.76.29.7 is the NAT’s public address).

Question 43 — Bloom’s Level: Level 3: Apply
Host 10.0.0.1, port 3345 sends a datagram out through a NAT router with address 138.76.29.7, which chooses port 5001. What source does the datagram carry on the Internet?
A. 10.0.0.1, port 3345
B. 10.0.0.1, port 5001
C. 138.76.29.7, port 3345
D. 138.76.29.7, port 5001
Answer: D. 138.76.29.7, port 5001
Explanation: Slide 68: the NAT router changes the datagram source from 10.0.0.1, 3345 to 138.76.29.7, 5001 and updates its table.

Question 44 — Bloom’s Level: Level 3: Apply
A reply arrives at the NAT router with destination 138.76.29.7, port 5001. What does the router do?
A. It drops the datagram because the port number is not known
B. It forwards the datagram unchanged on to the outside world
C. It looks up its table and rewrites the destination to 10.0.0.1, port 3345
D. It sends a copy of the datagram to every host in the network
Answer: C. It looks up its table and rewrites the destination to 10.0.0.1, port 3345
Explanation: Slide 68: for incoming datagrams the NAT router replaces (NAT IP, new port) with the stored (source IP, port) from its translation table, here 10.0.0.1, 3345.

Question 45 — Bloom’s Level: Level 3: Apply
In the 6-over-4 tunneling example, which source and destination does the outer IPv4 header carry on the B-to-C hop?
A. Source B, destination E
B. Source A, destination F
C. Source E, destination B
D. Source F, destination A
Answer: A. Source B, destination E
Explanation: Slide 75: B-to-C carries IPv6 inside IPv4 with outer src: B, dest: E; the inner IPv6 datagram keeps src A, dest F.

Question 46 — Bloom’s Level: Level 3: Apply
Using the flow table on slide 81, what happens to a datagram with source 1.2.3.4 and destination 9.9.9.9?
A. It is dropped
B. It is forwarded out port 2
C. It is sent to the controller
D. It is modified and forwarded
Answer: A. It is dropped
Explanation: Slide 81: the entry src=1.2.*.*, dest=*.*.*.* has action drop; the wildcard matches this datagram.

Question 47 — Bloom’s Level: Level 3: Apply
Which OpenFlow entry blocks all datagrams destined to TCP port 22?
A. Match IP source = 22, others wildcarded; action: forward
B. Match TCP destination port = 22; action: drop
C. Match TCP source port = 22 only; action: send to controller
D. Match destination MAC = 22, others wildcarded; action: drop
Answer: B. Match TCP destination port = 22; action: drop
Explanation: Slide 83: the firewall example blocks all datagrams destined to TCP port 22 (ssh) with the match TCP d-port = 22 and action drop.

Question 48 — Bloom’s Level: Level 3: Apply
A 4000-byte datagram crosses a link with MTU 1500 bytes, as in the slide. How many datagrams does it become?
A. 2
B. 3
C. 4
D. 5
Answer: B. 3
Explanation: Slide 102: each fragment carries 1480 bytes of data; the 3980 data bytes need 1480 + 1480 + 1020, so three smaller datagrams.

Question 49 — Bloom’s Level: Level 3: Apply
In the same example, what offset does the second fragment carry?
A. 148
B. 185
C. 370
D. 1480
Answer: B. 185
Explanation: Slide 102: offset = 1480/8 = 185 for the second fragment.

Question 50 — Bloom’s Level: Level 3: Apply
In the same example, what is the length of the last fragment (including its 20-byte header)?
A. 1020 bytes
B. 1040 bytes
C. 1480 bytes
D. 1500 bytes
Answer: B. 1040 bytes
Explanation: Slide 102: the last fragment carries 3980 − 2960 = 1020 bytes of data plus the 20-byte header, a length of 1040.

Question 51 — Bloom’s Level: Level 4: Analyze
Which statement correctly contrasts the data plane and the control plane?
A. Data plane: network-wide logic; control plane: local per-router function
B. Data plane: local per-router function; control plane: network-wide logic
C. Both are local per-router functions that have different names
D. Both are network-wide logic, one in hardware and one in software
Answer: B. Data plane: local per-router function; control plane: network-wide logic
Explanation: Slide 6: the data plane is a local per-router function deciding how a datagram is forwarded; the control plane is network-wide logic determining routes from source to destination.

Question 52 — Bloom’s Level: Level 4: Analyze
How do the per-router control plane and the SDN control plane differ?
A. Per-router: a remote controller installs tables; SDN: algorithms in every router
B. Per-router: tables are typed in by hosts; SDN: tables are learned by hosts
C. Per-router: algorithms in every router; SDN: a remote controller installs tables
D. They are identical, except that SDN runs on much slower hardware
Answer: C. Per-router: algorithms in every router; SDN: a remote controller installs tables
Explanation: Slides 7–8: per-router control: individual routing algorithm components in each router interact; SDN: a remote controller computes and installs forwarding tables.

Question 53 — Bloom’s Level: Level 4: Analyze
What is the main difference between the Internet’s best-effort model and ATM’s constant bit rate (CBR) model?
A. Best effort guarantees order and timing, while CBR guarantees nothing
B. CBR guarantees bandwidth only, while best effort guarantees against loss
C. Both guarantee exactly the same four properties for every flow
D. CBR guarantees rate, loss, order and timing; best effort guarantees none
Answer: D. CBR guarantees rate, loss, order and timing; best effort guarantees none
Explanation: Slide 10: Internet best effort: bandwidth none, loss no, order no, timing no; ATM CBR: constant rate, loss yes, order yes, timing yes.

Question 54 — Bloom’s Level: Level 4: Analyze
In the service-model table, which property does Diffserv not guarantee at all?
A. Timing
B. Bandwidth
C. Loss
D. Order
Answer: A. Timing
Explanation: Slide 10: Diffserv shows bandwidth “possible”, loss “possibly”, order “possibly”, timing “no”.

Question 55 — Bloom’s Level: Level 4: Analyze
What distinguishes ATM’s available bit rate (ABR) service from CBR in the table?
A. ABR guarantees loss and timing, but it does not guarantee order
B. ABR guarantees a minimum bandwidth and order, but not loss or timing
C. ABR guarantees a constant rate as well as timing for each flow
D. ABR guarantees nothing at all for any of the flows it carries
Answer: B. ABR guarantees a minimum bandwidth and order, but not loss or timing
Explanation: Slide 10: ABR shows bandwidth “guaranteed min”, loss no, order yes, timing no; CBR guarantees constant rate, loss, order and timing.

Question 56 — Bloom’s Level: Level 4: Analyze
Why does the router run forwarding in hardware and the routing algorithm in software?
A. Forwarding works in nanoseconds, while the control plane works in milliseconds
B. Forwarding is rare, whereas routing is carried out for every datagram
C. Forwarding needs a global view, while routing needs only local data
D. Hardware is cheaper than software for running the routing algorithms
Answer: A. Forwarding works in nanoseconds, while the control plane works in milliseconds
Explanation: Slide 14: the forwarding data plane (hardware) operates in a nanosecond time frame; the control plane (software) operates in a millisecond time frame.

Question 57 — Bloom’s Level: Level 4: Analyze
Which pairing of switching fabric and its limit is correct?
A. Memory: bus contention; bus: memory bandwidth; network: CPU speed
B. Memory: parallel cells; bus: parallel planes; network: the bus speed
C. Memory: memory bandwidth; bus: contention; network: parallelism
D. All three types are limited only by the speed of the output line rate
Answer: C. Memory: memory bandwidth; bus: contention; network: parallelism
Explanation: Slides 26–28: memory: speed limited by memory bandwidth; bus: bus contention; interconnection network: exploits parallelism via cells and multiple planes.

Question 58 — Bloom’s Level: Level 4: Analyze
What distinguishes input-port queueing from output-port queueing?
A. Input: arrivals exceed the output line speed; output: slow fabric
B. Input queues occur only with a bus; output queues only with a crossbar
C. They have the same cause and differ only in the name of the buffer
D. Input: slow fabric; output: arrivals exceed the output line speed
Answer: D. Input: slow fabric; output: arrivals exceed the output line speed
Explanation: Slides 30 and 32: input queueing occurs if the switch fabric is slower than the input ports combined; output buffering is needed when the arrival rate via the switch exceeds the output line speed.

Question 59 — Bloom’s Level: Level 4: Analyze
What causes HOL blocking at an input port?
A. The head datagram is waiting for a DHCP lease to be renewed first
B. The head datagram has a header checksum that does not verify
C. The head datagram is larger than the MTU of the output link
D. Output port contention: the head datagram waits and blocks those behind it
Answer: D. Output port contention: the head datagram waits and blocks those behind it
Explanation: Slide 30: output port contention means only one datagram can be transferred, so the blocked one at the front holds up the others behind it.

Question 60 — Bloom’s Level: Level 4: Analyze
Why can too much buffering be harmful?
A. It can add delay, hurting real-time apps and TCP response
B. It always increases the rate of loss at every one of the routers
C. It reduces the line speed of the output link that it feeds
D. It prevents any use of priority scheduling at the output port
Answer: A. It can add delay, hurting real-time apps and TCP response
Explanation: Slide 33: too much buffering can increase delays (particularly in home routers); long RTTs give poor real-time performance and sluggish TCP response.

Question 61 — Bloom’s Level: Level 4: Analyze
What is the difference between tail drop and priority drop in buffer management?
A. Tail drop discards the arriving packet; priority drop uses priorities
B. Tail drop removes the oldest packet; priority drop discards the arrival
C. Tail drop uses priorities, while priority drop never loses any packets
D. They are simply two different names for exactly the same policy
Answer: A. Tail drop discards the arriving packet; priority drop uses priorities
Explanation: Slide 34: tail drop: drop the arriving packet; priority: drop/remove on a priority basis.

Question 62 — Bloom’s Level: Level 4: Analyze
Which comparison of scheduling policies is correct?
A. Priority takes one packet from each class; RR serves the highest class
B. Both always serve the longest queue first, whatever the classes are
C. Both serve packets in the order classified, ignoring the classes
D. Priority serves the highest non-empty class; RR takes one packet per class
Answer: D. Priority serves the highest non-empty class; RR takes one packet per class
Explanation: Slides 36–37: priority sends from the highest-priority queue that has packets; round robin sends one complete packet from each class in turn.

Question 63 — Bloom’s Level: Level 4: Analyze
How does weighted fair queueing relate to round robin?
A. It replaces RR by serving only the heaviest class at all times
B. It is identical to RR, with no weights used for any of the classes
C. It removes the classes and serves all packets first come, first served
D. It generalizes RR with class weights, giving each class a minimum bandwidth
Answer: D. It generalizes RR with class weights, giving each class a minimum bandwidth
Explanation: Slide 38: WFQ is a generalized round robin; each class has weight wi and gets a weighted amount of service in each cycle, giving a minimum bandwidth guarantee per class.

Question 64 — Bloom’s Level: Level 4: Analyze
Which pairing for the two levels of network neutrality is correct?
A. Technical: scheduling and buffers; social: speech, innovation, competition
B. Technical: speech and competition; social: buffer management
C. Technical: IP fragmentation; social: allocation of IP addresses
D. Both levels concern only the length of the IP addresses in use
Answer: A. Technical: scheduling and buffers; social: speech, innovation, competition
Explanation: Slide 39: technical: how an ISP shares resources, via packet scheduling and buffer management; social/economic principles: protecting free speech, encouraging innovation and competition.

Question 65 — Bloom’s Level: Level 4: Analyze
How do Title II and Title I of the telecommunications acts differ for an ISP?
A. Title II covers information services; Title I imposes common carrier duties
B. Title II imposes common carrier duties; Title I covers information services
C. Both titles impose common carrier duties on every ISP in the country
D. Neither title gives the FCC any authority at all over an ISP
Answer: B. Title II imposes common carrier duties; Title I covers information services
Explanation: Slide 41: Title II imposes “common carrier duties” on telecommunications services; Title I applies to information services with no common carrier duties but grants FCC authority.

Question 66 — Bloom’s Level: Level 4: Analyze
Why do devices in the same subnet share common high-order bits?
A. Addresses have a subnet part (high-order bits) and a host part (low-order bits)
B. The host part occupies the high-order bits of every one of the addresses
C. Each device must copy the bits of its router’s MAC address
D. Only the low-order bits are ever used to identify the subnet part
Answer: A. Addresses have a subnet part (high-order bits) and a host part (low-order bits)
Explanation: Slide 48: IP addresses have structure: subnet part (devices in the same subnet have common high-order bits) and host part (remaining low-order bits).

Question 67 — Bloom’s Level: Level 4: Analyze
What does the recipe for defining subnets (detaching interfaces) reveal?
A. The whole network always turns out to be one single large subnet
B. Each host is always its own subnet, whatever the network looks like
C. Each isolated network is a subnet, so routers separate different subnets
D. Subnets exist only inside routers and never between interfaces
Answer: C. Each isolated network is a subnet, so routers separate different subnets
Explanation: Slide 49: detach each interface from its host or router, creating islands of isolated networks; each isolated network is called a subnet.

Question 68 — Bloom’s Level: Level 4: Analyze
Why does the DHCP client broadcast its discover message?
A. It wants every host in the network to learn its new IP address
B. DHCP servers always run on the very same host as the client
C. It has no address yet and does not know where a DHCP server is
D. Broadcast messages are never able to reach any of the routers
Answer: C. It has no address yet and does not know where a DHCP server is
Explanation: Slide 55: the client broadcasts “is there a DHCP server out there?” from source 0.0.0.0, with no knowledge of a server’s address.

Question 69 — Bloom’s Level: Level 4: Analyze
How does hierarchical addressing help route advertisement?
A. Each organization must advertise its own complete list of addresses
B. The ISP advertises every one of the host addresses separately
C. Routers ignore the prefixes and use only the full host addresses
D. An ISP can advertise one prefix, such as 200.23.16.0/20, covering all its organizations
Answer: D. An ISP can advertise one prefix, such as 200.23.16.0/20, covering all its organizations
Explanation: Slide 60: hierarchical addressing allows efficient advertisement of routing information; the ISP says “send me anything with addresses beginning 200.23.16.0/20”.

Question 70 — Bloom’s Level: Level 4: Analyze
When Organization 1 moves from Fly-By-Night-ISP to ISPs-R-Us, why do datagrams for 200.23.18.0/23 reach it?
A. ISPs-R-Us advertises a more specific route, and the longest prefix wins
B. The /20 route of Fly-By-Night-ISP is deleted from every router
C. Datagrams go to both ISPs and one of them simply discards them
D. The shortest matching prefix is always the one that is chosen
Answer: A. ISPs-R-Us advertises a more specific route, and the longest prefix wins
Explanation: Slide 61: ISPs-R-Us advertises a more specific route to Organization 1, and longest prefix matching selects it over the /20.

Question 71 — Bloom’s Level: Level 4: Analyze
Why does NAT need a translation table with port numbers?
A. Port numbers are used only to encrypt the datagram in transit
B. The table lists every public host that exists on the Internet
C. Many hosts share one public address, so (address, port) pairs identify the host
D. The table is used to assign new private addresses to the hosts
Answer: C. Many hosts share one public address, so (address, port) pairs identify the host
Explanation: Slide 67: the NAT router remembers every (source IP, port #) to (NAT IP, new port #) translation pair in the table and uses it for incoming datagrams.

Question 72 — Bloom’s Level: Level 4: Analyze
Why is NAT described as controversial?
A. It makes the IPv6 header longer than the header in IPv4
B. It prevents all of the hosts from having private addresses
C. Port manipulation by a layer-3 device breaks the end-to-end argument
D. It requires every host to run DHCP twice before sending data
Answer: C. Port manipulation by a layer-3 device breaks the end-to-end argument
Explanation: Slide 69: NAT is controversial: routers should only process up to layer 3, and port number manipulation by a network-layer device violates the end-to-end argument.

Question 73 — Bloom’s Level: Level 4: Analyze
What is missing from the IPv6 header compared with IPv4, and why?
A. Checksum, fragmentation/reassembly and options, to speed up routers
B. Source and destination addresses, to make the header shorter
C. The payload length, since IPv6 datagrams are always one size
D. Priority and flow label, because they are no longer needed
Answer: A. Checksum, fragmentation/reassembly and options, to speed up routers
Explanation: Slide 71: compared with IPv4 there is no checksum (to speed processing at routers), no fragmentation/reassembly and no options.

Question 74 — Bloom’s Level: Level 4: Analyze
Why is tunneling used in the move from IPv4 to IPv6?
A. All routers are replaced on a single agreed flag day
B. IPv6 cannot be carried by any link layer protocol at all
C. Not all routers upgrade at once, so IPv6 rides inside IPv4 datagrams
D. IPv4 routers understand every one of the IPv6 headers directly
Answer: C. Not all routers upgrade at once, so IPv6 rides inside IPv4 datagrams
Explanation: Slide 72: not all routers can be upgraded simultaneously (no “flag days”); tunneling carries an IPv6 datagram as payload in an IPv4 datagram among IPv4 routers.

Question 75 — Bloom’s Level: Level 4: Analyze
Evaluate the statement that the forwarding or flow tables are built by the data plane itself.
A. Incorrect: the control plane computes the tables (next chapter)
B. Correct: each input port builds its own table all by itself
C. Correct: the switching fabric computes the tables on its own
D. Incorrect: because forwarding tables do not really exist at all
Answer: A. Incorrect: the control plane computes the tables (next chapter)
Explanation: Slide 99: forwarding tables or flow tables are computed by the control plane (next chapter).

Question 76 — Bloom’s Level: Level 5: Evaluate
A colleague says best-effort service is a poor design because it guarantees nothing. Which judgment is best supported?
A. Weak: simple design spread widely, and provisioning makes it good enough
B. Strong: real-time applications need guarantees if they are to work
C. Strong: the slides show that best effort is always the fastest
D. Weak: because best effort actually guarantees in-order delivery
Answer: A. Weak: simple design spread widely, and provisioning makes it good enough
Explanation: Slide 12: simplicity of mechanism allowed wide deployment; sufficient bandwidth provisioning, replicated services and congestion control help; “it’s hard to argue with the success of best-effort”.

Question 77 — Bloom’s Level: Level 5: Evaluate
Can a table with only destination-based forwarding block all datagrams to TCP port 22?
A. No: blocking needs a match on the transport port, which generalized forwarding gives
B. Yes: the destination IP address already contains the port number
C. Yes: every router drops by TCP port number by default anyway
D. No: the TCP port number can never be matched by any table
Answer: A. No: blocking needs a match on the transport port, which generalized forwarding gives
Explanation: Slides 17 and 83: destination-based forwarding uses only the destination IP; the OpenFlow firewall example matches the TCP destination port 22 and drops.

Question 78 — Bloom’s Level: Level 5: Evaluate
A designer wants to keep a 1M-entry forwarding table at line speed. Which approach do the slides support?
A. Search the table one entry at a time, in software on the CPU
B. Use a TCAM, which finds an address in one clock cycle
C. Shrink the table by removing the entries with the longest prefixes
D. Move the lookup into the routing processor in the control plane
Answer: B. Use a TCAM, which finds an address in one clock cycle
Explanation: Slide 23: longest prefix matching is often performed using TCAMs, which retrieve an address in one clock cycle regardless of table size (about 1M entries in a Cisco Catalyst).

Question 79 — Bloom’s Level: Level 5: Evaluate
A router must reach hundreds of Tbps of switching capacity. Which fabric approach is best supported by the slides?
A. A single shared bus, like the one in the Cisco 5600 router
B. An interconnection network with parallel switching planes, as in the Cisco CRS
C. Copying each packet into system memory under direct CPU control
D. One single 3x3 crossbar switch that is used for every packet
Answer: B. An interconnection network with parallel switching planes, as in the Cisco CRS
Explanation: Slides 27 and 29: a 32 Gbps bus is sufficient for access routers; the Cisco CRS uses 8 parallel switching planes for up to 100’s of Tbps.

Question 80 — Bloom’s Level: Level 5: Evaluate
A student claims only output ports can cause queueing in a router. Judge the claim.
A. Correct: input ports never queue any of the datagrams they receive
B. Correct: HOL blocking happens only at output ports of the router
C. Incorrect: input ports can queue too, with HOL blocking when the fabric is slow
D. Incorrect: because no port in a router ever queues a datagram
Answer: C. Incorrect: input ports can queue too, with HOL blocking when the fabric is slow
Explanation: Slide 30: if the switch fabric is slower than the input ports combined, queueing may occur at input queues, with delay, loss and HOL blocking.

Question 81 — Bloom’s Level: Level 5: Evaluate
An ISP’s scheduler always serves its own video traffic first. Which concern do the slides link to such priority scheduling?
A. Fragmentation of the video datagrams as they cross the network
B. Exhaustion of the pool of IPv4 addresses held by the ISP
C. The loss of the DHCP lease held by each of the customers
D. Who gets the best performance, a network neutrality question
Answer: D. Who gets the best performance, a network neutrality question
Explanation: Slide 31: priority scheduling raises the question of who gets the best performance (network neutrality).

Question 82 — Bloom’s Level: Level 5: Evaluate
An engineer proposes giving routers very large buffers to remove all delay problems. Judge this proposal.
A. Sound: more buffering always lowers the delay seen by every flow
B. Sound: bigger buffers remove any need for packet scheduling
C. Flawed: buffers are not able to hold any datagrams at all
D. Flawed: too much buffering adds delay for real-time apps and TCP
Answer: D. Flawed: too much buffering adds delay for real-time apps and TCP
Explanation: Slide 33: too much buffering can increase delays (particularly in home routers); long RTTs give poor real-time performance and sluggish TCP response.

Question 83 — Bloom’s Level: Level 5: Evaluate
A network must give each traffic class a minimum bandwidth guarantee. Which scheduler is best supported?
A. First come, first served
B. Strict priority scheduling
C. Tail drop with a single queue
D. Weighted fair queueing
Answer: D. Weighted fair queueing
Explanation: Slide 38: WFQ gives a minimum bandwidth guarantee per traffic class; FCFS and plain priority offer none.

Question 84 — Bloom’s Level: Level 5: Evaluate
An ISP sells a “fast lane” to content providers who pay. Which 2015 FCC rule does this conflict with?
A. No blocking of lawful content
B. No fragmentation of datagrams
C. No paid prioritization
D. No use of private addresses
Answer: C. No paid prioritization
Explanation: Slide 40: the three rules are no blocking, no throttling and no paid prioritization (“shall not engage in paid prioritization”).

Question 85 — Bloom’s Level: Level 5: Evaluate
An ISP blocks a harmful but lawful-looking attack stream as reasonable network management. Judge this against the FCC rule.
A. Possibly allowed: the rule says “subject to reasonable network management”
B. Always prohibited: the rule allows no exception of any kind
C. Always required: the FCC orders ISPs to block all such traffic
D. Irrelevant: the rule covers only IPv6 traffic and nothing else
Answer: A. Possibly allowed: the rule says “subject to reasonable network management”
Explanation: Slide 40: the ISP “shall not block lawful content … subject to reasonable network management”.

Question 86 — Bloom’s Level: Level 5: Evaluate
Why does the classification of an ISP as a telecommunications or an information service matter?
A. It decides which IP version the ISP is required to deploy
B. Duties differ: Title II imposes common carrier duties, Title I does not
C. It decides the length of the block of addresses an ISP holds
D. It decides whether the ISP is allowed to run NAT at all
Answer: B. Duties differ: Title II imposes common carrier duties, Title I does not
Explanation: Slide 41: the answer really matters from a regulatory standpoint: Title II imposes common carrier duties; Title I applies to information services without them.

Question 87 — Bloom’s Level: Level 5: Evaluate
Judge the claim that DHCP is worse than hard-coding addresses in a config file.
A. Supported: DHCP prevents hosts from ever reusing an address
B. Supported: hard-coded addresses suit mobile users much better
C. Unsupported: DHCP is plug-and-play, reuses addresses and supports mobile users
D. Unsupported: because DHCP is not able to assign any address
Answer: C. Unsupported: DHCP is plug-and-play, reuses addresses and supports mobile users
Explanation: Slides 52–53: hard-coding is done by a sysadmin; DHCP is “plug-and-play”, allows reuse of addresses and supports mobile users who join and leave.

Question 88 — Bloom’s Level: Level 5: Evaluate
An organization wants to change ISP without renumbering its devices. Which approach do the slides support?
A. Hierarchical addressing with no NAT used in the local network
B. A longer subnet mask configured on each of the hosts inside
C. IPv6 tunneling used between the hosts and their first router
D. NAT with private addresses, since only the NAT address depends on the ISP
Answer: D. NAT with private addresses, since only the NAT address depends on the ISP
Explanation: Slide 66: with NAT, you can change ISP without changing the addresses of devices in the local network.

Question 89 — Bloom’s Level: Level 5: Evaluate
A manager claims NAT is a good security feature on its own. Which judgment fits the slides?
A. Entirely true: NAT removes every other kind of security risk
B. False: NAT makes the inside devices visible to the whole world
C. False: NAT has no effect at all on the addressability of hosts
D. Partly true: inside devices are hidden, but NAT remains controversial
Answer: D. Partly true: inside devices are hidden, but NAT remains controversial
Explanation: Slide 66: security: devices inside the local net are not directly addressable or visible to the outside world; slide 69 lists NAT’s controversies.

Question 90 — Bloom’s Level: Level 5: Evaluate
Critics say NAT should not exist because IPv6 solves the shortage. How do the slides weigh this?
A. Critics are right, and NAT has disappeared from all of the networks
B. Critics have a point, but NAT is here to stay in home and cellular nets
C. Critics are wrong, since IPv6 does not address the shortage at all
D. NAT is used only in the oldest networks that are still running
Answer: B. Critics have a point, but NAT is here to stay in home and cellular nets
Explanation: Slide 69: the address shortage should be solved by IPv6, but NAT is here to stay: extensively used in home and institutional nets and 4G/5G cellular nets.

Question 91 — Bloom’s Level: Level 5: Evaluate
What is a drawback of NAT noted in the slides?
A. Servers behind a NAT cannot make any outgoing connections
B. The NAT changes all of the local addresses into IPv6 addresses
C. The NAT strips the time to live from every datagram it sees
D. A client connecting to a server behind the NAT faces a traversal problem
Answer: D. A client connecting to a server behind the NAT faces a traversal problem
Explanation: Slide 69: NAT traversal: what if a client wants to connect to a server behind NAT?

Question 92 — Bloom’s Level: Level 5: Evaluate
Judge the decision to drop the checksum from the IPv6 header.
A. Poor: it is what makes the IPv6 header a fixed length
B. Reasonable: it is what allows options to be added in IPv6
C. Reasonable: it speeds up processing at routers
D. Poor: it removes the source address from the IPv6 header
Answer: C. Reasonable: it speeds up processing at routers
Explanation: Slide 71: what’s missing compared with IPv4: no checksum (to speed processing at routers).

Question 93 — Bloom’s Level: Level 5: Evaluate
A plan upgrades all routers to IPv6 on a single day. Judge it.
A. Realistic: every router already runs the very same software version
B. Realistic: IPv4 headers can be read directly by IPv6 routers
C. Unrealistic: because IPv6 uses 32-bit addresses just as IPv4 does
D. Unrealistic: not all routers can be upgraded at once; no flag days
Answer: D. Unrealistic: not all routers can be upgraded at once; no flag days
Explanation: Slide 72: not all routers can be upgraded simultaneously; no “flag days”; tunneling is used with mixed IPv4 and IPv6 routers.

Question 94 — Bloom’s Level: Level 5: Evaluate
A vendor says IPv6 will be adopted in a few years because it is much better. Which evidence from the slides questions this?
A. Deployment has taken 25 years and counting, with ~40% of clients on IPv6
B. IPv6 adoption reached the full 100% of clients back in 2011
C. Every single US government domain is already IPv6 capable
D. IPv6 has never been deployed on any production network
Answer: A. Deployment has taken 25 years and counting, with ~40% of clients on IPv6
Explanation: Slides 76–77: ~40% of Google clients use IPv6 (2023); a long (long!) time for deployment, 25 years and counting.

Question 95 — Bloom’s Level: Level 5: Evaluate
A designer claims one match+action abstraction cannot cover routers, switches, firewalls and NAT. Judge this.
A. Correct: each device needs a completely separate abstraction
B. Correct: only routers are able to make use of match+action
C. Incorrect: each is a match+action device with its own matches and actions
D. Incorrect: because all four use identical matches and actions
Answer: C. Incorrect: each is a match+action device with its own matches and actions
Explanation: Slide 85: the match+action abstraction unifies different kinds of devices: router, switch, firewall and NAT, each with its own match and action.

Question 96 — Bloom’s Level: Level 5: Evaluate
An administrator wants hosts h5 and h6 to reach h3 or h4 via s1 and then s2. Which approach do the slides support?
A. Changing the IP addresses of hosts h5 and h6 in the network
B. Disabling the flow tables on s1 so that it forwards by default
C. Orchestrated flow tables installed by the controller across the switches
D. Using a single destination-based table on switch s3 alone
Answer: C. Orchestrated flow tables installed by the controller across the switches
Explanation: Slides 86–87: orchestrated tables can create network-wide behavior, such as sending h5/h6 datagrams to h3 or h4 via s1 and then s2.

Question 97 — Bloom’s Level: Level 5: Evaluate
Which benefit of moving from proprietary middleboxes to white boxes with open APIs is supported by the slides?
A. More software innovation and differentiation through match+action
B. Cheaper proprietary hardware for each one of the functions
C. Fewer functions being available inside the network overall
D. Complete removal of SDN control from the network’s design
Answer: A. More software innovation and differentiation through match+action
Explanation: Slide 92: a move away from proprietary hardware to white-box hardware with an open API, programmable local actions via match+action, and innovation/differentiation in software.

Question 98 — Bloom’s Level: Level 5: Evaluate
Middleboxes such as NAT, firewalls and caches sit inside the network. How do the slides evaluate this against the Internet’s architecture?
A. They fit perfectly, because the network is where intelligence belongs
B. They are required by the thin waist of the IP hourglass
C. They exist only at the application layer, outside the network
D. They are the “love handles” of the hourglass, at odds with edge intelligence
Answer: D. They are the “love handles” of the hourglass, at odds with edge intelligence
Explanation: Slides 94–95: middleboxes operating inside the network are the middle-age “love handles” of the hourglass; the architecture says intelligence is end to end.

Question 99 — Bloom’s Level: Level 5: Evaluate
Why do the slides give the end-end argument against implementing reliable data transfer only inside the network?
A. The network is unable to store packets of any kind in its routers
B. It can be fully correct only with the end applications; in-network help only boosts performance
C. Applications never need reliable data transfer of any kind
D. End hosts have no knowledge about their own application data
Answer: B. It can be fully correct only with the end applications; in-network help only boosts performance
Explanation: Slide 97: the function can completely and correctly be implemented only with the knowledge and help of the application at the end points; an incomplete in-network version may be a performance enhancement.

Question 100 — Bloom’s Level: Level 5: Evaluate
A student says a router in the path reassembles each fragmented datagram before forwarding it. Judge this.
A. Correct: every router along the path reassembles the fragments
B. Correct: reassembly happens at the first router after the source
C. Incorrect: because fragments are never reassembled by anyone
D. Incorrect: fragments are reassembled only at the destination host
Answer: D. Incorrect: fragments are reassembled only at the destination host
Explanation: Slide 101: a large IP datagram is divided (“fragmented”) within the net and “reassembled” only at the destination.


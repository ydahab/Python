# Information Retrieval: 100 Multiple-Choice Questions
## Control Plane: Routing

Level 2: Understand: 25 · Level 3: Apply: 25 · Level 4: Analyze: 25 · Level 5: Evaluate: 25 · Total 100

Question 1 — Bloom’s Level: Level 2: Understand
According to the roadmap, which protocols handle intra-ISP routing and routing among ISPs?
A. OSPF for intra-ISP routing and BGP for routing among ISPs
B. BGP for intra-ISP routing and OSPF for routing among ISPs
C. SNMP for intra-ISP routing and ICMP for routing among ISPs
D. OpenFlow for both intra-ISP routing and routing among ISPs
Answer: A. OSPF for intra-ISP routing and BGP for routing among ISPs
Explanation: Slide 3: roadmap items: intra-ISP routing: OSPF; routing among ISPs: BGP.

Question 2 — Bloom’s Level: Level 2: Understand
What are the two approaches to structuring the network control plane named on slide 4?
A. Per-router control and logically centralized control (SDN)
B. Hardware control and software control inside each of the routers
C. Link-state control and packet-switched control across the links
D. Static control and dynamic control that is applied at the hosts
Answer: A. Per-router control and logically centralized control (SDN)
Explanation: Slide 4: two approaches to structuring the network control plane: per-router control (traditional) and logically centralized control (software defined networking).

Question 3 — Bloom’s Level: Level 2: Understand
How does the slide distinguish forwarding from routing?
A. Forwarding determines the source-to-destination route; routing moves packets to an output
B. Forwarding moves packets to an output; routing determines the source-to-destination route
C. Both terms mean choosing the output link for each arriving packet
D. Forwarding is done only by hosts, and routing is done only by links
Answer: B. Forwarding moves packets to an output; routing determines the source-to-destination route
Explanation: Slide 4: forwarding: move packets from the router’s input to the appropriate router output (data plane); routing: determine the route taken by packets from source to destination (control plane).

Question 4 — Bloom’s Level: Level 2: Understand
In the per-router control plane, where does the routing algorithm run?
A. In one remote server that every router must contact for routes
B. In the end hosts located at the edge of the network only
C. In the physical layer of each of the links between routers
D. In components inside each and every router, which interact
Answer: D. In components inside each and every router, which interact
Explanation: Slide 5: individual routing algorithm components in each and every router interact in the control plane.

Question 5 — Bloom’s Level: Level 2: Understand
In the SDN control plane, what does the remote controller do?
A. It computes forwarding tables and installs them in routers
B. It forwards each packet itself instead of the routers
C. It measures the cost of each link and sends it to the hosts
D. It runs the routing algorithm inside each router’s hardware
Answer: A. It computes forwarding tables and installs them in routers
Explanation: Slide 6: the remote controller computes and installs forwarding tables in routers.

Question 6 — Bloom’s Level: Level 2: Understand
What is the goal of a routing protocol?
A. To store a copy of every packet that passes through each router
B. To assign IP addresses to all of the hosts that are in the network
C. To remove all of the links that carry any heavy traffic at all
D. To determine “good” paths from sending hosts to the receiving host
Answer: D. To determine “good” paths from sending hosts to the receiving host
Explanation: Slide 9: routing protocol goal: determine “good” paths (equivalently, routes) from sending hosts to the receiving host, through the network of routers.

Question 7 — Bloom’s Level: Level 2: Understand
What is a path, according to the slides?
A. A single link that directly joins two neighboring routers together
B. The complete set of all routers that belong to one single ISP
C. The sequence of routers traversed from source host to destination host
D. The time that a packet spends waiting in a router’s output queue
Answer: C. The sequence of routers traversed from source host to destination host
Explanation: Slide 9: path: the sequence of routers packets traverse from a given initial source host to the final destination host.

Question 8 — Bloom’s Level: Level 2: Understand
Which of these can “good” mean for a path?
A. Shortest packets, oldest routers, or smallest ISP
B. Most hops, most routers, or most links
C. Least cost, fastest, or least congested
D. Highest cost, slowest, or most congested
Answer: C. Least cost, fastest, or least congested
Explanation: Slide 9: “good” can mean least “cost”, “fastest” or “least congested”.

Question 9 — Bloom’s Level: Level 2: Understand
In the graph abstraction G = (N, E), what do N and E represent?
A. N is the set of links and E is the set of routers
B. N is the set of routers and E is the set of links
C. N is the set of hosts and E is the set of ISPs
D. N is the set of costs and E is the set of paths
Answer: B. N is the set of routers and E is the set of links
Explanation: Slide 10: N: the set of routers; E: the set of links.

Question 10 — Bloom’s Level: Level 2: Understand
What does the notation c(a,b) denote in the graph abstraction?
A. The shortest path cost from a to b through all nodes
B. The number of links between a and b
C. The total traffic carried by the router a
D. The cost of the direct link connecting a and b
Answer: D. The cost of the direct link connecting a and b
Explanation: Slide 10: c a,b is the cost of the direct link connecting a and b, e.g., c w,z = 5 and c u,z = ∞.

Question 11 — Bloom’s Level: Level 2: Understand
Who defines the link costs, and how might they be defined?
A. The network operator, e.g., always 1, or inversely related to bandwidth
B. The hosts, always equal to the packet length measured in bytes
C. The routers, always directly proportional to the link bandwidth
D. The ISP’s customers, always equal to the age of the link in use
Answer: A. The network operator, e.g., always 1, or inversely related to bandwidth
Explanation: Slide 10: cost is defined by the network operator: could always be 1, or inversely related to bandwidth, or inversely related to congestion.

Question 12 — Bloom’s Level: Level 2: Understand
What do “global” routing algorithms assume?
A. Routers initially know only the link costs to attached neighbors
B. Routers know nothing at all about the link costs in the network
C. Only one single router in the network knows the whole topology
D. All routers have complete topology and link cost information
Answer: D. All routers have complete topology and link cost information
Explanation: Slide 11: global: all routers have complete topology and link cost info — “link state” algorithms.

Question 13 — Bloom’s Level: Level 2: Understand
How do “decentralized” routing algorithms compute routes?
A. By one single router that computes every route for the network
B. By iterative computation and exchange of information with neighbors
C. By reading the topology from a central table that all routers share
D. By broadcasting every one of the link costs to all routers at once
Answer: B. By iterative computation and exchange of information with neighbors
Explanation: Slide 11: decentralized: an iterative process of computation, exchange of info with neighbors; routers initially only know link costs to attached neighbors — “distance vector” algorithms.

Question 14 — Bloom’s Level: Level 2: Understand
What is the difference between dynamic and static routing in the classification slide?
A. Dynamic: routes never change at all; static: they change every second
B. Dynamic: routes are found by hosts; static: they are found by routers
C. Dynamic: routes change more quickly; static: they change slowly
D. Dynamic and static differ only in how the link cost is defined
Answer: C. Dynamic: routes change more quickly; static: they change slowly
Explanation: Slide 11: static: routes change slowly over time; dynamic: routes change more quickly, with periodic updates or in response to link cost changes.

Question 15 — Bloom’s Level: Level 2: Understand
How does Dijkstra’s link-state algorithm learn the network topology and link costs?
A. Through a request that is sent to each neighbor, one after another
B. By guessing the link costs from the delays that packets experience
C. By reading the costs from the hosts that sit at the edge of the network
D. Through a “link state broadcast”, so all nodes hold the same information
Answer: D. Through a “link state broadcast”, so all nodes hold the same information
Explanation: Slide 13: centralized: topology and link costs known to all nodes, accomplished via link state broadcast; all nodes have the same info.

Question 16 — Bloom’s Level: Level 2: Understand
What does Dijkstra’s algorithm compute?
A. The least-cost paths from one source to all other nodes, giving its forwarding table
B. The least-cost path between every pair of nodes, all at the same time
C. The path with the smallest number of nodes between two given nodes
D. The cost of the single most expensive link found in the network
Answer: A. The least-cost paths from one source to all other nodes, giving its forwarding table
Explanation: Slide 13: computes least-cost paths from one node (“source”) to all other nodes and gives the forwarding table for that node.

Question 17 — Bloom’s Level: Level 2: Understand
What does it mean that Dijkstra’s algorithm is iterative?
A. After a single iteration it already knows every least-cost path
B. It repeats until the link costs in the network stop changing
C. After k iterations it knows the least-cost paths to k destinations
D. It must be restarted at every other node in turn to finish
Answer: C. After k iterations it knows the least-cost paths to k destinations
Explanation: Slide 13: iterative: after k iterations, know the least-cost path to k destinations.

Question 18 — Bloom’s Level: Level 2: Understand
In Dijkstra’s algorithm, what is D(v)?
A. The current estimate of the least-cost path cost from the source to v
B. The direct link cost from the source to each one of its neighbors
C. The number of hops that lie between the source and the node v
D. The set of the nodes whose least-cost paths are already known
Answer: A. The current estimate of the least-cost path cost from the source to v
Explanation: Slide 13: D(v): current estimate of the cost of the least-cost path from the source to destination v.

Question 19 — Bloom’s Level: Level 2: Understand
In Dijkstra’s algorithm, what is p(v)?
A. The priority that the node v is given inside of the queue
B. The cost of the one link that enters the node v from its neighbor
C. The predecessor node on the path from the source to v
D. The number of different paths that lead from the source to v
Answer: C. The predecessor node on the path from the source to v
Explanation: Slide 13: p(v): predecessor node along the path from the source to v.

Question 20 — Bloom’s Level: Level 2: Understand
In Dijkstra’s algorithm, what does the set N' contain?
A. The nodes that are directly adjacent to the source node only
B. The nodes that have the highest current D(v) estimates of all
C. The nodes that have not been examined by the algorithm so far
D. The nodes whose least-cost path is definitively known
Answer: D. The nodes whose least-cost path is definitively known
Explanation: Slide 13: N': set of nodes whose least-cost path is definitively known.

Question 21 — Bloom’s Level: Level 2: Understand
How does Dijkstra’s initialization set D(v) for each node v?
A. D(v) = 0 for every single node v that is in the network
B. D(v) = infinity for each and every direct neighbor of the node u
C. D(v) = c(u,v) if v is adjacent to u; else infinity
D. D(v) = the number of hops that separate the node u from v
Answer: C. D(v) = c(u,v) if v is adjacent to u; else infinity
Explanation: Slide 14: if v is adjacent to u then D(v) = c u,v, else D(v) = ∞ (u initially knows the direct-path cost only to its direct neighbors).

Question 22 — Bloom’s Level: Level 2: Understand
What update does Dijkstra’s loop apply after adding node w to N'?
A. D(v) = D(w) + c(w,v) for every one of the nodes in the network
B. D(v) = max(D(v), D(w) + c(w,v)) for all of the nodes v in N'
C. D(v) = min(D(v), D(w) + c(w,v)) for v adjacent to w, not in N'
D. D(w) = min(D(v)) taken over all of the nodes that are in N'
Answer: C. D(v) = min(D(v), D(w) + c(w,v)) for v adjacent to w, not in N'
Explanation: Slide 14: update D(v) for all v adjacent to w and not in N': D(v) = min(D(v), D(w) + c w,v).

Question 23 — Bloom’s Level: Level 2: Understand
What does the Bellman-Ford equation state?
A. Dx(y) = max over neighbors v of { c(x,v) + Dv(y) }
B. Dx(y) = sum over neighbors v of { c(x,v) }
C. Dx(y) = min over neighbors v of { c(x,v) + Dv(y) }
D. Dx(y) = min over all nodes y of { Dv(y) }
Answer: C. Dx(y) = min over neighbors v of { c(x,v) + Dv(y) }
Explanation: Slide 32: let Dx(y) be the cost of the least-cost path from x to y; then Dx(y) = min v { c x,v + Dv(y) }, the min taken over all neighbors v of x.

Question 24 — Bloom’s Level: Level 2: Understand
What is the key idea of the distance vector algorithm?
A. Each node broadcasts the full network topology to all of the nodes
B. Each node waits until a central controller hands it its routes
C. Each node computes its routes without exchanging any message
D. Each node sends its own distance vector estimate to neighbors from time to time
Answer: D. Each node sends its own distance vector estimate to neighbors from time to time
Explanation: Slide 34: key idea: from time to time, each node sends its own distance vector estimate to its neighbors; the estimates converge to the actual least cost.

Question 25 — Bloom’s Level: Level 2: Understand
What does it mean that the DV algorithm is “self-stopping”?
A. Each node notifies neighbors only when its DV changes; otherwise nothing happens
B. The algorithm stops after a fixed number of iterations have run
C. The algorithm stops only when the central controller says so
D. Each node sends its updates at fixed intervals and never stops
Answer: A. Each node notifies neighbors only when its DV changes; otherwise nothing happens
Explanation: Slide 35: distributed, self-stopping: each node notifies neighbors only when its DV changes; if no notification is received, no actions are taken.

Question 26 — Bloom’s Level: Level 3: Apply
How many nodes and how many links does the graph on slide 10 have?
A. 6 nodes and 9 links
B. 6 nodes and 6 links
C. 9 nodes and 6 links
D. 5 nodes and 9 links
Answer: A. 6 nodes and 9 links
Explanation: Slide 10: N = {u, v, w, x, y, z} has 6 routers and E lists 9 links: (u,v), (u,x), (v,x), (v,w), (x,w), (x,y), (w,y), (w,z), (y,z).

Question 27 — Bloom’s Level: Level 3: Apply
On slide 10, what is the cost c(u,z)?
A. 5, which is the very same value as c(w,z) on the slide
B. Infinity, as u and z are not directly connected
C. 0, because u and z are two nodes of one single graph
D. 1, which is the default link cost in every graph of this kind
Answer: B. Infinity, as u and z are not directly connected
Explanation: Slide 10: e.g., c w,z = 5 and c u,z = ∞; the cost is ∞ when two nodes are not direct neighbors (slide 13).

Question 28 — Bloom’s Level: Level 3: Apply
A network operator wants low cost for high-bandwidth links. Which cost definition from the slides fits?
A. A cost that is always 1 for every link
B. A cost inversely related to bandwidth
C. A cost directly related to bandwidth
D. A cost equal to the number of routers
Answer: B. A cost inversely related to bandwidth
Explanation: Slide 10: cost may be inversely related to bandwidth, so a high-bandwidth link gets a low cost.

Question 29 — Bloom’s Level: Level 3: Apply
A router knows the complete topology and all link costs. Which class of algorithm is it running?
A. A distance vector algorithm
B. A static algorithm that never changes routes
C. A link-state algorithm
D. A decentralized algorithm
Answer: C. A link-state algorithm
Explanation: Slide 11: global: all routers have complete topology and link cost info — “link state” algorithms.

Question 30 — Bloom’s Level: Level 3: Apply
A router initially knows only the link costs to its attached neighbors. Which class of algorithm is it running?
A. A link-state algorithm
B. A global algorithm
C. An algorithm with no message exchange
D. A distance vector algorithm
Answer: D. A distance vector algorithm
Explanation: Slide 11: decentralized: routers initially only know link costs to attached neighbors — “distance vector” algorithms.

Question 31 — Bloom’s Level: Level 3: Apply
After Dijkstra’s algorithm has run for 4 iterations, to how many destinations does it know the least-cost path?
A. 2 destinations
B. 3 destinations
C. 4 destinations
D. All destinations
Answer: C. 4 destinations
Explanation: Slide 13: iterative: after k iterations, know the least-cost path to k destinations.

Question 32 — Bloom’s Level: Level 3: Apply
In the Dijkstra example from source u, what are D(v), D(w) and D(x) after initialization?
A. D(v) = 2, D(w) = 5, D(x) = 1
B. D(v) = 1, D(w) = 2, D(x) = 5
C. D(v) = ∞, D(w) = 5, D(x) = 1
D. D(v) = 2, D(w) = ∞, D(x) = 3
Answer: A. D(v) = 2, D(w) = 5, D(x) = 1
Explanation: Slide 15: initialization: for all adjacent nodes, D(a) = c u,a, which gives 2 for v, 5 for w and 1 for x (y and z are ∞).

Question 33 — Bloom’s Level: Level 3: Apply
After initialization in that example, which node is added to N' first?
A. v
B. w
C. x
D. y
Answer: C. x
Explanation: Slides 16–17: find a not in N' such that D(a) is a minimum; D(x) = 1 is the smallest, so x is added, giving N' = {u, x}.

Question 34 — Bloom’s Level: Level 3: Apply
In the example, after x is added to N', what is the new D(w)?
A. 3
B. 4
C. 5
D. 6
Answer: B. 4
Explanation: Slide 17: D(w) = min(D(w), D(x) + c x,w) = min(5, 1+3) = 4.

Question 35 — Bloom’s Level: Level 3: Apply
After x is added, what is the new D(y)?
A. 1
B. 2
C. 3
D. ∞
Answer: B. 2
Explanation: Slide 17: D(y) = min(D(y), D(x) + c x,y) = min(∞, 1+1) = 2.

Question 36 — Bloom’s Level: Level 3: Apply
In what order are nodes added to N' in the example, starting from u?
A. u, v, w, x, y, z
B. u, x, y, v, w, z
C. u, x, v, y, w, z
D. u, y, x, v, w, z
Answer: B. u, x, y, v, w, z
Explanation: Slides 17–24: N' grows as ux, uxy, uxyv, uxyvw and finally uxyvwz.

Question 37 — Bloom’s Level: Level 3: Apply
After y is added to N', what is the new D(w)?
A. 2
B. 3
C. 4
D. 5
Answer: B. 3
Explanation: Slide 19: D(w) = min(D(w), D(y) + c y,w) = min(4, 2+1) = 3.

Question 38 — Bloom’s Level: Level 3: Apply
After y is added to N', what is the new D(z)?
A. 2
B. 3
C. 4
D. ∞
Answer: C. 4
Explanation: Slide 19: D(z) = min(D(z), D(y) + c y,z) = min(∞, 2+2) = 4.

Question 39 — Bloom’s Level: Level 3: Apply
At the end of the example, what is the least cost from u to w and its predecessor?
A. Cost 3, with predecessor y
B. Cost 4, with predecessor x
C. Cost 5, with predecessor u
D. Cost 3, with predecessor x
Answer: A. Cost 3, with predecessor y
Explanation: Slides 21–26: D(w) = 3 with p(w) = y, so the least-cost path to w is u, x, y, w.

Question 40 — Bloom’s Level: Level 3: Apply
In the resulting forwarding table of u, which outgoing link is used to reach z?
A. (u,v)
B. (u,w)
C. (u,x)
D. (u,z)
Answer: C. (u,x)
Explanation: Slide 27: the forwarding table sends traffic to v directly via (u,v) and to all other destinations via (u,x).

Question 41 — Bloom’s Level: Level 3: Apply
In the resulting forwarding table of u, how is destination v reached?
A. Via x, by using the link (u,x) as the next hop
B. Via w, by using the link (u,w) as the next hop
C. Via y, by using the link (u,y) as the next hop
D. Directly, over the link (u,v)
Answer: D. Directly, over the link (u,v)
Explanation: Slide 27: the route from u to v is direct, (u,v); the route to all other destinations is via x.

Question 42 — Bloom’s Level: Level 3: Apply
Dijkstra’s algorithm makes n(n+1)/2 comparisons for n nodes. How many comparisons for n = 10?
A. 45
B. 55
C. 100
D. 110
Answer: B. 55
Explanation: Slide 29: n(n+1)/2 comparisons. Steps: 10 × 11 / 2 = 55.

Question 43 — Bloom’s Level: Level 3: Apply
How many comparisons does the same formula give for n = 100?
A. 5000
B. 5050
C. 10,000
D. 10,100
Answer: B. 5050
Explanation: Slide 29: n(n+1)/2. Steps: 100 × 101 / 2 = 5050.

Question 44 — Bloom’s Level: Level 3: Apply
In the same example, suppose Dv(z) were 1 instead of 5. What would Du(z) be, and the next hop?
A. 3, with next hop v
B. 4, with next hop x
C. 1, with next hop v
D. 8, with next hop w
Answer: A. 3, with next hop v
Explanation: Slide 32 (equation) applied to slide 33: min{2+1, 1+3, 5+3} = min{3, 4, 8} = 3, achieved by v.

Question 45 — Bloom’s Level: Level 3: Apply
In the Bellman-Ford example, u’s neighbors v, x, w have Dv(z) = 5, Dx(z) = 3 and Dw(z) = 3, with link costs c(u,v) = 2, c(u,x) = 1, c(u,w) = 5. What is Du(z)?
A. 3
B. 4
C. 7
D. 8
Answer: B. 4
Explanation: Slide 33: Du(z) = min{2+5, 1+3, 5+3} = min{7, 4, 8} = 4.

Question 46 — Bloom’s Level: Level 3: Apply
In the same example, which neighbor is u’s next hop toward z?
A. v
B. w
C. x
D. z
Answer: C. x
Explanation: Slide 33: the node achieving the minimum (x) is the next hop on the estimated least-cost path to destination z.

Question 47 — Bloom’s Level: Level 3: Apply
A DV node x gets a new estimate from neighbor v. Which equation does it apply for each node y?
A. Dx(y) ← min over v of { c(x,v) + Dv(y) }
B. Dx(y) ← c(x,v) for every one of the neighbors v of the node x
C. Dx(y) ← Dv(y) − c(x,v) for the neighbor that is the nearest
D. Dx(y) ← max over v of { Dv(y) } taken over all neighbors v
Answer: A. Dx(y) ← min over v of { c(x,v) + Dv(y) }
Explanation: Slide 34: when x receives a new DV estimate from any neighbor, it updates its own DV using the B-F equation: Dx(y) ← min v { c x,v + Dv(y) } for each node y in N.

Question 48 — Bloom’s Level: Level 3: Apply
A node receives a neighbor’s DV update but its own DV to every destination stays the same. What does it do?
A. Nothing: neighbors are notified only if its DV changed
B. It sends its own DV to all of the nodes in the whole network
C. It restarts the algorithm again from the very beginning
D. It asks a central controller to supply it with new routes
Answer: A. Nothing: neighbors are notified only if its DV changed
Explanation: Slide 35: recompute DV estimates using the DV received from the neighbor; if the DV to any destination has changed, notify neighbors.

Question 49 — Bloom’s Level: Level 3: Apply
In the DV example at t=0, what is node a’s estimate Da(c)?
A. 1, since the node c is only two hops away from the node a
B. Infinity, since a has no direct link to c
C. 8, which is the very same value as the estimate Da(b)
D. 0, since the node a is the source node of the computation
Answer: B. Infinity, since a has no direct link to c
Explanation: Slide 36: all nodes have estimates to nearest neighbors only; Da(b) = 8, Da(d) = 1, Da(a) = 0 and Da(c) = ∞.

Question 50 — Bloom’s Level: Level 3: Apply
In the DV example at t=0, what are a’s estimates to itself and to its neighbors b and d?
A. Da(a) = 0, Da(b) = 1, Da(d) = 8
B. Da(a) = 0, Da(b) = 8, Da(d) = 1
C. Da(a) = 1, Da(b) = 8, Da(d) = 0
D. Da(a) = ∞, Da(b) = 8, Da(d) = 1
Answer: B. Da(a) = 0, Da(b) = 8, Da(d) = 1
Explanation: Slide 36: DV in a: Da(a) = 0, Da(b) = 8, Da(d) = 1; all other entries are ∞.

Question 51 — Bloom’s Level: Level 4: Analyze
How do the per-router and SDN control planes differ?
A. Per-router: a remote controller installs tables; SDN: algorithms in routers
B. Per-router: an algorithm in each router; SDN: a controller installs tables
C. Per-router: the hosts compute routes; SDN: the links compute routes
D. They are the same, except that SDN is used with wireless links
Answer: B. Per-router: an algorithm in each router; SDN: a controller installs tables
Explanation: Slides 5–6: per-router control plane has algorithm components in each router; SDN has a remote controller that computes and installs forwarding tables.

Question 52 — Bloom’s Level: Level 4: Analyze
Why does a routing algorithm’s cost definition matter for oscillation?
A. Fixed costs always create oscillations in the routes chosen
B. Congestion-based costs vary with traffic and can make routes oscillate
C. Bandwidth-based costs depend on the clock that a host uses
D. Costs never have any effect on how the routes get chosen
Answer: B. Congestion-based costs vary with traffic and can make routes oscillate
Explanation: Slides 10 and 30: costs may be inversely related to congestion; when link costs depend on traffic volume, route oscillations are possible.

Question 53 — Bloom’s Level: Level 4: Analyze
Which statement correctly contrasts link-state and distance vector algorithms?
A. Link-state: only neighbor costs are known; DV: complete topology
B. Both classes need all routers to know the complete topology
C. Neither class needs any exchange of information between routers
D. Link-state: complete topology known; DV: only neighbor costs at the start
Answer: D. Link-state: complete topology known; DV: only neighbor costs at the start
Explanation: Slide 11: global (link state) vs decentralized (distance vector) information.

Question 54 — Bloom’s Level: Level 4: Analyze
How do the information needs of Dijkstra’s and the DV algorithm differ at the start?
A. Dijkstra needs the whole topology; DV needs only attached neighbors’ costs
B. Dijkstra needs only neighbor costs; DV needs the whole topology
C. Both of the algorithms need only the costs of attached neighbors
D. Both of the algorithms need the whole topology before they begin
Answer: A. Dijkstra needs the whole topology; DV needs only attached neighbors’ costs
Explanation: Slides 11 and 13: link state uses global topology via broadcast; distance vector begins with only neighbors’ link costs.

Question 55 — Bloom’s Level: Level 4: Analyze
How do the slides contrast dynamic and static routing on the speed of change?
A. Static routes change more quickly than any of the dynamic routes
B. Both of them change at exactly the very same rate at all times
C. Dynamic routes change faster, with periodic updates; static routes change slowly
D. Dynamic routes change only when some host is rebooted
Answer: C. Dynamic routes change faster, with periodic updates; static routes change slowly
Explanation: Slide 11: how fast do routes change? dynamic: routes change more quickly, periodic updates or in response to link cost changes; static: routes change slowly over time.

Question 56 — Bloom’s Level: Level 4: Analyze
Why does Dijkstra’s algorithm need every node to have the same topology information?
A. Each node computes least-cost paths from complete link-state information
B. Each node only forwards the results that other nodes computed
C. Each node needs the topology information for its neighbors only
D. The algorithm stops once every node holds different information
Answer: A. Each node computes least-cost paths from complete link-state information
Explanation: Slide 13: centralized: network topology and link costs are known to all nodes via link state broadcast; all nodes have the same info.

Question 57 — Bloom’s Level: Level 4: Analyze
What does the choice of the node w with minimum D(w) outside N' guarantee?
A. It is the node that lies closest to the destination host
B. Its least-cost path is then definitively known, so it joins N'
C. It is the node that has the fewest links attached to it
D. It is the node whose attached link cost is the highest
Answer: B. Its least-cost path is then definitively known, so it joins N'
Explanation: Slides 13–14: N' is the set of nodes whose least-cost path is definitively known; each loop finds the w not in N' with minimum D(w) and adds it.

Question 58 — Bloom’s Level: Level 4: Analyze
What is the relationship between the forwarding table and Dijkstra’s result?
A. The forwarding table is simply the list of all the D(v) values
B. The forwarding table is built before the algorithm is run
C. The forwarding table holds the predecessor of every one of the links
D. It gives the source’s forwarding table: an outgoing link per destination
Answer: D. It gives the source’s forwarding table: an outgoing link per destination
Explanation: Slides 13 and 27: Dijkstra gives the forwarding table for that node; slide 27 shows the destination and outgoing link pairs, e.g., (u,v) and (u,x).

Question 59 — Bloom’s Level: Level 4: Analyze
Why is D(v) after initialization “but may not be minimum cost”?
A. Costs to neighbors are always larger than the real least cost
B. The initialization sets the cost of every node to infinity
C. Costs to neighbors are removed from the table at initialization
D. Only neighbor costs are known, and a path through other nodes may be cheaper
Answer: D. Only neighbor costs are known, and a path through other nodes may be cheaper
Explanation: Slide 14: u initially knows the direct-path cost only to direct neighbors, but that may not be the minimum cost (example: D(w) improves from 5 to 3 on slides 15–26).

Question 60 — Bloom’s Level: Level 4: Analyze
In the example, why does D(z) stay 4 when w is added to N'?
A. The link between w and z does not exist in this network
B. The node w has not yet been added to the set N' at all
C. Node z is already in the set N' at that step of the loop
D. The route through w costs 3+5 = 8, more than the current 4
Answer: D. The route through w costs 3+5 = 8, more than the current 4
Explanation: Slide 23: D(z) = min(D(z), D(w) + c w,z) = min(4, 3+5) = 4.

Question 61 — Bloom’s Level: Level 4: Analyze
Why can the least-cost path tree be built after the algorithm ends?
A. By tracing the predecessor nodes p(v) back to the source
B. By sorting the D(v) values in order from smallest to largest
C. By repeating the algorithm from every other node in turn
D. By counting how many links there are in the whole topology
Answer: A. By tracing the predecessor nodes p(v) back to the source
Explanation: Slide 28: construct the least-cost-path tree by tracing predecessor nodes.

Question 62 — Bloom’s Level: Level 4: Analyze
What do the slides say about ties in Dijkstra’s algorithm?
A. Ties cannot exist when link costs are positive
B. Ties must be broken by choosing the lowest node name
C. Ties make the algorithm run forever
D. Ties can exist and can be broken arbitrarily
Answer: D. Ties can exist and can be broken arbitrarily
Explanation: Slide 28: ties can exist (can be broken arbitrarily).

Question 63 — Bloom’s Level: Level 4: Analyze
Why is Dijkstra’s algorithm complexity O(n²) in the basic form?
A. Each iteration doubles the number of nodes that must be checked
B. Each of n iterations checks nodes not in N: n(n+1)/2 comparisons
C. Each node sends n messages to every one of its neighbors
D. The algorithm must be run n times from the very same source
Answer: B. Each of n iterations checks nodes not in N: n(n+1)/2 comparisons
Explanation: Slide 29: each of n iterations needs to check all nodes w not in N; n(n+1)/2 comparisons gives O(n²).

Question 64 — Bloom’s Level: Level 4: Analyze
Why is the overall message complexity of link-state routing O(n²)?
A. Each router’s message crosses O(n) links, and each of n routers broadcasts
B. Each router sends only one message, to a single neighbor
C. Each router’s message crosses only one link in the network
D. Each router sends a message for every possible path it knows
Answer: A. Each router’s message crosses O(n) links, and each of n routers broadcasts
Explanation: Slide 29: each router must broadcast its link state to the other n routers; each message crosses O(n) links, so overall O(n²).

Question 65 — Bloom’s Level: Level 4: Analyze
How do the slides relate the cost of an efficient broadcast to the number of link crossings?
A. It needs O(n²) link crossings for each single message sent
B. Efficient broadcast takes O(n) link crossings per message from one source
C. It needs just one single link crossing for each message
D. It needs a number of crossings equal to the number of paths
Answer: B. Efficient broadcast takes O(n) link crossings per message from one source
Explanation: Slide 29: efficient broadcast algorithms: O(n) link crossings to disseminate a broadcast message from one source.

Question 66 — Bloom’s Level: Level 4: Analyze
What condition causes route oscillations with Dijkstra’s algorithm?
A. Link costs that depend on the traffic volume
B. Link costs that are always fixed at the value of 1
C. Link costs that are set to infinity on every link
D. Link costs that are set once and by hand by an operator
Answer: A. Link costs that depend on the traffic volume
Explanation: Slide 30: when link costs depend on traffic volume, route oscillations are possible.

Question 67 — Bloom’s Level: Level 4: Analyze
In the oscillation scenario, why do the routes keep switching?
A. Each router deletes its own table after one second passes
B. The link costs are chosen at random by each of the hosts
C. A new routing changes traffic and so link costs, leading to another routing
D. The routers wait for a central controller to approve routes
Answer: C. A new routing changes traffic and so link costs, leading to another routing
Explanation: Slide 30: given these costs, find new routing, resulting in new costs; the cycle repeats (link costs are directional and volume-dependent).

Question 68 — Bloom’s Level: Level 4: Analyze
Which part of the Bellman-Ford equation represents what neighbor v already knows?
A. c(x,v), which is the direct cost from the node x to node v
B. min v, which is the minimum taken over all of the nodes
C. Dv(y), v’s own estimated least-cost to y
D. Dx(y), which is the least cost from y back to the node x
Answer: C. Dv(y), v’s own estimated least-cost to y
Explanation: Slide 32: c x,v is the direct cost of the link from x to v; Dv(y) is v’s estimated least-cost-path cost to y; the min is taken over all neighbors v of x.

Question 69 — Bloom’s Level: Level 4: Analyze
Why does the Bellman-Ford equation take the minimum over neighbors only?
A. Node x can reach y only through its own links to some hosts
B. Node x has no information about any node that is a neighbor
C. Node x must reach every destination by direct links alone
D. Node x reaches y only via a neighbor, so it picks the cheapest one
Answer: D. Node x reaches y only via a neighbor, so it picks the cheapest one
Explanation: Slide 32: Dx(y) = min v { c x,v + Dv(y) }, min taken over all neighbors v of x; slide 33: the neighbor achieving the minimum is the next hop.

Question 70 — Bloom’s Level: Level 4: Analyze
How does the DV algorithm choose the next hop to a destination?
A. The neighbor that achieves the minimum in the equation
B. The neighbor that has the smallest direct link cost to x
C. The neighbor that is closest to the destination in hops
D. The neighbor that sent its distance vector most recently
Answer: A. The neighbor that achieves the minimum in the equation
Explanation: Slide 33: the node achieving the minimum (x) is the next hop on the estimated least-cost path to the destination.

Question 71 — Bloom’s Level: Level 4: Analyze
What does the DV key idea say about the estimates Dx(y) over time?
A. They always equal the actual least cost from the very start
B. They grow without any bound as the updates keep arriving
C. Under minor, natural conditions they converge to the actual least cost
D. They converge only when a controller steps in to help them
Answer: C. Under minor, natural conditions they converge to the actual least cost
Explanation: Slide 34: under minor, natural conditions, the estimate Dx(y) converges to the actual least cost dx(y).

Question 72 — Bloom’s Level: Level 4: Analyze
Which pair of events triggers a local iteration of the DV algorithm?
A. The expiry of a global timer that has been set by a controller
B. A broadcast of the full topology sent out by every router
C. A request that a host makes to the router for a new route
D. A local link cost change, or a DV update from a neighbor
Answer: D. A local link cost change, or a DV update from a neighbor
Explanation: Slide 35: iterative, asynchronous: each local iteration is caused by a local link cost change or a DV update message from a neighbor.

Question 73 — Bloom’s Level: Level 4: Analyze
Why is the DV algorithm described as distributed?
A. Each node uses neighbors’ vectors and notifies them only when its DV changes
B. One single node computes for all of the others and informs them
C. Every node broadcasts its results to the whole network always
D. Every node waits for the very same time before it computes
Answer: A. Each node uses neighbors’ vectors and notifies them only when its DV changes
Explanation: Slide 35: distributed, self-stopping: each node notifies neighbors only when its DV changes; neighbors then notify theirs only if necessary.

Question 74 — Bloom’s Level: Level 4: Analyze
What features does the DV example at t=0 include beyond simple symmetric links?
A. All links have exactly the same costs in both directions
B. Every node already knows every other node
C. A controller is attached to all nodes
D. A few asymmetries: a missing link and a larger cost
Answer: D. A few asymmetries: a missing link and a larger cost
Explanation: Slide 36: all nodes have distance estimates to nearest neighbors only; a few asymmetries: a missing link and a larger cost.

Question 75 — Bloom’s Level: Level 4: Analyze
What three steps do all nodes perform at each iteration of the DV example?
A. Receive neighbors’ DVs, compute a new local DV, and send it to neighbors
B. Broadcast the whole topology, run Dijkstra, and update the table
C. Wait for a controller, install a table, and report to the hosts
D. Reset all the estimates, send out a probe, and await the replies
Answer: A. Receive neighbors’ DVs, compute a new local DV, and send it to neighbors
Explanation: Slides 37–42: all nodes receive distance vectors from neighbors, compute their new local distance vector, and send their new local distance vector to neighbors.

Question 76 — Bloom’s Level: Level 5: Evaluate
A trainee says control-plane routing decides how each arriving packet is moved to an output port. Judge it.
A. Correct: routing moves each arriving packet to an output port
B. Incorrect: that is forwarding; routing determines the source-to-destination route
C. Correct: routing and forwarding are in fact the very same thing
D. Incorrect: routing is carried out at the link layer of each node
Answer: B. Incorrect: that is forwarding; routing determines the source-to-destination route
Explanation: Slide 4: forwarding moves packets from the router’s input to the appropriate output; routing determines the route taken by packets from source to destination.

Question 77 — Bloom’s Level: Level 5: Evaluate
A student says in SDN each router still runs its own routing algorithm. Judge this.
A. Incorrect: a controller computes the tables and installs them in routers
B. Correct: SDN changes only the link costs that each router uses
C. Correct: SDN removes the controller from the control plane
D. Incorrect: SDN removes the forwarding tables from the routers
Answer: A. Incorrect: a controller computes the tables and installs them in routers
Explanation: Slide 6: the SDN control plane has a remote controller that computes and installs forwarding tables in routers.

Question 78 — Bloom’s Level: Level 5: Evaluate
A student says a shortest-hop path is always a “good” path. Judge this claim.
A. Supported: good always means that the path has the fewest hops
B. Not supported: “good” can be least cost, fastest or least congested
C. Supported: good always means that the path is least congested
D. Not supported: because paths in a network have no cost at all
Answer: B. Not supported: “good” can be least cost, fastest or least congested
Explanation: Slide 9: “good”: least “cost”, “fastest”, “least congested”.

Question 79 — Bloom’s Level: Level 5: Evaluate
An operator wants to steer traffic away from congested links. Which design choice and risk do the slides suggest?
A. Costs always equal to 1, which brings no risk of any kind
B. Costs inversely related to bandwidth only, risking some loops
C. Costs set to infinity on all links, risking that no route exists
D. Cost inversely related to congestion, with a risk of oscillations
Answer: D. Cost inversely related to congestion, with a risk of oscillations
Explanation: Slides 10 and 30: costs may be related to congestion, and when link costs depend on traffic volume route oscillations are possible.

Question 80 — Bloom’s Level: Level 5: Evaluate
Static routing is proposed for a network whose link costs change with traffic every second. Judge it.
A. Good fit: static routes change quickly as the traffic changes
B. Good fit: static routing does not need any link costs at all
C. Poor fit: static routes change slowly; dynamic routing tracks cost changes
D. Poor fit: static routing always oscillates between two routes
Answer: C. Poor fit: static routes change slowly; dynamic routing tracks cost changes
Explanation: Slide 11: static: routes change slowly over time; dynamic: routes change more quickly, periodic or in response to link cost changes.

Question 81 — Bloom’s Level: Level 5: Evaluate
A student says each DV node must know the full network topology to compute routes. Judge it.
A. Correct: a DV node needs the full topology of the whole network
B. Correct: a DV node needs a map that a controller supplies it with
C. Incorrect: a DV node needs no information from anywhere at all
D. Incorrect: each node uses its neighbors’ costs and distance vectors
Answer: D. Incorrect: each node uses its neighbors’ costs and distance vectors
Explanation: Slides 11 and 34: decentralized; routers start with link costs to neighbors and exchange distance vector estimates.

Question 82 — Bloom’s Level: Level 5: Evaluate
A router has limited topology knowledge but can talk to neighbors. Which algorithm class fits this setting?
A. Link state, which needs complete topology held at every router
B. Neither of them, since neighbors cannot exchange any message
C. Static routing, in which no updates are ever exchanged
D. Distance vector, which uses neighbor costs and exchanged vectors
Answer: D. Distance vector, which uses neighbor costs and exchanged vectors
Explanation: Slides 11 and 34: decentralized distance vector algorithms start with link costs to attached neighbors.

Question 83 — Bloom’s Level: Level 5: Evaluate
A colleague claims link-state routing works without any information broadcast. Judge it.
A. Correct: each node learns its information only from its neighbors
B. Correct: the topology is simply guessed by each one of the nodes
C. Incorrect: all nodes learn the costs via a link state broadcast
D. Incorrect: because link-state routing does not use any costs
Answer: C. Incorrect: all nodes learn the costs via a link state broadcast
Explanation: Slide 13: topology and link costs are known to all nodes through link state broadcast.

Question 84 — Bloom’s Level: Level 5: Evaluate
A network wants every router to hold identical, complete topology information. Which approach fits?
A. Distance vector routing with a neighbor-only exchange of vectors
B. Static routing that is configured without any broadcast at all
C. Link-state routing with a link state broadcast
D. A routing algorithm that runs at the hosts and not the routers
Answer: C. Link-state routing with a link state broadcast
Explanation: Slide 13: link-state: topology and link costs are known to all nodes via link state broadcast; all nodes have the same info.

Question 85 — Bloom’s Level: Level 5: Evaluate
A student claims Dijkstra’s algorithm finds routes between all pairs of nodes in one run. Judge this.
A. Incorrect: one run finds paths from one source to all other nodes
B. Correct: a single run finds the least-cost paths for all node pairs
C. Correct: a single run finds paths only to the source’s neighbors
D. Incorrect: a single run finds the path to only one destination
Answer: A. Incorrect: one run finds paths from one source to all other nodes
Explanation: Slide 13: computes least-cost paths from one node (“source”) to all other nodes.

Question 86 — Bloom’s Level: Level 5: Evaluate
A student says nodes in N' may still get cheaper paths later in the algorithm. Judge this.
A. Correct: every node in N' is revised again in each loop pass
B. Incorrect: N' holds nodes whose least-cost path is already known
C. Correct: N' holds only the nodes whose cost is infinity
D. Incorrect: N' holds all of the nodes in the graph from the start
Answer: B. Incorrect: N' holds nodes whose least-cost path is already known
Explanation: Slide 13: N': set of nodes whose least-cost path is definitively known.

Question 87 — Bloom’s Level: Level 5: Evaluate
A student says the initial D(v) of a neighbor is always its final least cost. Judge this using the example.
A. Correct: D(w) stays at 5 from the start through to the end
B. Correct: D(w) falls all the way down to 1 by the end
C. Incorrect: D(w) starts at 5 but ends at 3 via y
D. Incorrect: D(w) rises up to infinity by the end of the run
Answer: C. Incorrect: D(w) starts at 5 but ends at 3 via y
Explanation: Slides 15 and 26: D(w) begins as 5 (via u) and is reduced to 4 and then 3 with predecessor y.

Question 88 — Bloom’s Level: Level 5: Evaluate
A student says D(w) is still 5 after x joins N'. Judge this using the example.
A. Correct: D(w) stays at the value 5 after x joins N'
B. Correct: D(w) becomes the value 1 after x has joined N'
C. Incorrect: D(w) becomes infinity after x has joined N'
D. Incorrect: D(w) becomes min(5, 1+3) = 4
Answer: D. Incorrect: D(w) becomes min(5, 1+3) = 4
Explanation: Slide 17: D(w) = min(D(w), D(x) + c x,w) = min(5, 1+3) = 4.

Question 89 — Bloom’s Level: Level 5: Evaluate
A student says the least-cost path from u to z goes through w, because w is adjacent to z. Judge this using the example.
A. Correct: the path through w is the cheapest path to the node z
B. Correct: the node z can be reached only through the node w
C. Incorrect: the node z is not reachable from the node u at all
D. Incorrect: u, x, y, z costs 4, while going via w costs 3+5 = 8
Answer: D. Incorrect: u, x, y, z costs 4, while going via w costs 3+5 = 8
Explanation: Slides 19 and 23: D(z) = 4 with predecessor y, and the update through w gives min(4, 3+5) = 4.

Question 90 — Bloom’s Level: Level 5: Evaluate
A student says u should reach v through x because x is on every path in the example. Judge it using the forwarding table.
A. Correct: all of the destinations in the example use the node x
B. Incorrect: u reaches v directly; only other destinations use x
C. Correct: the node v is reached through the link (u,w)
D. Incorrect: the node v is reached through the link (u,y)
Answer: B. Incorrect: u reaches v directly; only other destinations use x
Explanation: Slide 27: the route from u to v is direct, and the route to all other destinations is via x.

Question 91 — Bloom’s Level: Level 5: Evaluate
Two nodes tie for the minimum D during Dijkstra’s loop. Judge the effect on correctness.
A. Harmful: the algorithm must stop whenever a tie occurs
B. Harmful: the algorithm must be restarted from the beginning
C. Acceptable only if the source node is first renamed by hand
D. Acceptable: ties may be broken arbitrarily
Answer: D. Acceptable: ties may be broken arbitrarily
Explanation: Slide 28: ties can exist (can be broken arbitrarily).

Question 92 — Bloom’s Level: Level 5: Evaluate
A designer says Dijkstra’s algorithm can never be faster than O(n²). Judge this.
A. Correct: O(n²) is the proven optimum for the algorithm in all cases
B. Correct: it always takes exactly n(n+1)/2 comparisons to finish
C. Incorrect: more efficient implementations exist, O(n log n)
D. Incorrect: it can always be done in a time that is only O(n)
Answer: C. Incorrect: more efficient implementations exist, O(n log n)
Explanation: Slide 29: n(n+1)/2 comparisons gives O(n²), but more efficient implementations are possible: O(n log n).

Question 93 — Bloom’s Level: Level 5: Evaluate
A student claims the message complexity of link-state routing is only O(n). Judge it.
A. Correct: a router sends a single message over a single link
B. Incorrect: each of n routers’ messages crosses O(n) links, giving O(n²)
C. Correct: only one router in the network needs to broadcast
D. Incorrect: because the message complexity is exactly O(1)
Answer: B. Incorrect: each of n routers’ messages crosses O(n) links, giving O(n²)
Explanation: Slide 29: each router’s message crosses O(n) links; overall message complexity: O(n²).

Question 94 — Bloom’s Level: Level 5: Evaluate
Evaluate the claim that route oscillations could occur if all link costs were fixed at 1.
A. Unsupported: oscillations need traffic-dependent link costs
B. Supported: fixed costs of 1 always lead to oscillations
C. Supported: any network with all costs equal has loops
D. Unsupported: because oscillations can never occur in routing
Answer: A. Unsupported: oscillations need traffic-dependent link costs
Explanation: Slide 30: when link costs depend on traffic volume, route oscillations are possible; slide 10 notes costs could always be 1.

Question 95 — Bloom’s Level: Level 5: Evaluate
Is it right to say that the Bellman-Ford step uses only neighbors’ estimates and direct link costs?
A. No: the equation needs the full topology of the whole network
B. No: the equation needs the controller’s tables to be applied
C. Yes: Dx(y) = min v { c(x,v) + Dv(y) } uses just these
D. Yes, but it also needs every node’s list of complete paths
Answer: C. Yes: Dx(y) = min v { c(x,v) + Dv(y) } uses just these
Explanation: Slide 32: direct cost from x to v plus v’s estimated least-cost-path cost to y, minimized over neighbors.

Question 96 — Bloom’s Level: Level 5: Evaluate
In the Bellman-Ford example, the neighbor w offers 5+3 = 8. Why is w not chosen as next hop?
A. The node w is not adjacent to the node u in this network
B. The total of 8 is the smallest of the three totals shown
C. Another neighbor, x, offers a smaller total, 1+3 = 4
D. The next hop must always be the neighbor that is closest
Answer: C. Another neighbor, x, offers a smaller total, 1+3 = 4
Explanation: Slide 33: min{2+5, 1+3, 5+3} = 4, achieved by x, which is the next hop toward z.

Question 97 — Bloom’s Level: Level 5: Evaluate
A student says a node’s initial DV already gives the final least costs. Judge this.
A. Incorrect: the initial DV has only neighbor costs; estimates then converge
B. Correct: the initial estimates are always the final estimates
C. Correct: the final costs are set by hand by the network operator
D. Incorrect: the initial DV contains nothing but infinity values
Answer: A. Incorrect: the initial DV has only neighbor costs; estimates then converge
Explanation: Slides 34 and 36: at t=0 nodes know only nearest-neighbor costs; estimates converge to the actual least cost under minor natural conditions.

Question 98 — Bloom’s Level: Level 5: Evaluate
A manager worries that DV nodes must send updates constantly even when nothing changes. Judge this.
A. Justified: updates must be sent out again every single second
B. Justified: each node floods all of the nodes on a regular basis
C. Unfounded: because DV nodes never send any updates at all
D. Unfounded: nodes notify neighbors only when their DV changes
Answer: D. Unfounded: nodes notify neighbors only when their DV changes
Explanation: Slide 35: self-stopping: each node notifies neighbors only when its DV changes; no notification received, no actions taken.

Question 99 — Bloom’s Level: Level 5: Evaluate
Does the DV algorithm require all nodes to iterate in lockstep?
A. Yes: every node has to iterate at exactly the very same instant
B. No: it is asynchronous, each iteration triggered by a change or an update
C. Yes: a global clock starts every one of the iterations in turn
D. No: because DV nodes never need to iterate at any point
Answer: B. No: it is asynchronous, each iteration triggered by a change or an update
Explanation: Slide 35: iterative, asynchronous: each local iteration caused by a local link cost change or a DV update message from a neighbor.

Question 100 — Bloom’s Level: Level 5: Evaluate
A student concludes that because DV needs only neighbor information, it needs no iteration. Judge it.
A. Correct: DV finishes after one single computation at each node
B. Correct: DV needs only one single message from each neighbor
C. Incorrect: DV iterates only at the hosts and not at the routers
D. Incorrect: DV iterates in receive-compute-send rounds until convergence
Answer: D. Incorrect: DV iterates in receive-compute-send rounds until convergence
Explanation: Slides 35–43: each node recomputes its DV as neighbors’ vectors arrive; the example shows iterations at t=1 and t=2 and “…and so on”.


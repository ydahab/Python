# Information Retrieval: 100 Multiple-Choice Questions
## Transport Layer

Level 2: Understand: 25 · Level 3: Apply: 25 · Level 4: Analyze: 25 · Level 5: Evaluate: 25 · Total 100

Question 1 — Bloom’s Level: Level 2: Understand
What does “logical communication” mean for the transport layer?
A. Each host is physically wired to every other host it exchanges messages with
B. Processes on different hosts exchange messages as if the hosts were directly connected
C. Applications must know every router on the path to the receiving host
D. Transport protocols run inside the routers along the path between hosts
Answer: B. Processes on different hosts exchange messages as if the hosts were directly connected
Explanation: Slide 4 and its notes: the transport layer provides logical communication between application processes on different hosts; from the application’s view the hosts seem directly connected.

Question 2 — Bloom’s Level: Level 2: Understand
What does the sender-side transport layer do with an application message?
A. It reassembles arriving segments into the original message for the app
B. It breaks the message into segments and hands them to the network layer
C. It chooses the route that each segment takes across the Internet
D. It turns the message into a physical signal for the link to carry
Answer: B. It breaks the message into segments and hands them to the network layer
Explanation: Slide 4: the sender breaks application messages into segments and passes them to the network layer; the receiver reassembles segments into messages.

Question 3 — Bloom’s Level: Level 2: Understand
In the household analogy (Ann’s and Bill’s houses), what does the network-layer protocol correspond to?
A. The postal service
B. Ann and Bill, who hand letters to the kids in their house
C. The kids who send and receive the letters
D. The envelopes that carry each letter
Answer: A. The postal service
Explanation: Slides 5–6: hosts = houses, processes = kids, app messages = letters, transport protocol = Ann and Bill, network-layer protocol = postal service.

Question 4 — Bloom’s Level: Level 2: Understand
How do the network layer and the transport layer differ, according to the slides?
A. Network layer: between hosts; transport layer: between processes
B. Network layer: between processes; transport layer: between hosts
C. Both layers provide communication only between hosts
D. Both layers provide communication only between processes
Answer: A. Network layer: between hosts; transport layer: between processes
Explanation: Slide 6: the network layer provides communication between hosts; the transport layer provides communication between processes, relying on and enhancing network-layer services.

Question 5 — Bloom’s Level: Level 2: Understand
Which description matches UDP?
A. Reliable, in-order delivery that starts with a connection setup
B. Delivery with a bandwidth guarantee given to every single flow
C. Delivery with a delay guarantee given to every single flow
D. Unreliable, unordered delivery; a no-frills extension of best-effort IP
Answer: D. Unreliable, unordered delivery; a no-frills extension of best-effort IP
Explanation: Slide 9: UDP is unreliable, unordered delivery and a no-frills extension of “best-effort” IP; TCP gives reliable in-order delivery, congestion control, flow control and connection setup.

Question 6 — Bloom’s Level: Level 2: Understand
What does multiplexing at the sender involve?
A. Handling data from several sockets and adding a header used later for demultiplexing
B. Using header information to deliver arriving segments to the correct socket
C. Splitting a single socket into many parallel connections to one receiver
D. Removing the transport header before the data goes to the network layer
Answer: A. Handling data from several sockets and adding a header used later for demultiplexing
Explanation: Slide 11: multiplexing as sender: handle data from multiple sockets and add a transport header (later used for demultiplexing).

Question 7 — Bloom’s Level: Level 2: Understand
What does a receiving host use to direct a segment to the appropriate socket?
A. IP addresses and the port numbers
B. The payload length of the segment
C. The checksum in the segment header
D. The order in which segments arrived
Answer: A. IP addresses and the port numbers
Explanation: Slide 22: the host uses IP addresses and port numbers to direct the segment to the appropriate socket.

Question 8 — Bloom’s Level: Level 2: Understand
What identifies a TCP socket at the receiver?
A. Only the destination port number carried in the segment header
B. Only the destination IP address together with the length field
C. A 4-tuple of source IP, source port, destination IP and destination port
D. The sequence number of the first segment sent on the connection
Answer: C. A 4-tuple of source IP, source port, destination IP and destination port
Explanation: Slide 25: a TCP socket is identified by a 4-tuple; the receiver uses all four values to direct a segment to the appropriate socket.

Question 9 — Bloom’s Level: Level 2: Understand
On what does UDP demultiplexing rely?
A. The four-tuple of source and destination addresses and ports
B. The source IP address only
C. The destination port number only
D. The source port number only
Answer: C. The destination port number only
Explanation: Slide 27: UDP demultiplexes using the destination port number (only); TCP uses the 4-tuple.

Question 10 — Bloom’s Level: Level 2: Understand
Which of these is a stated reason for using UDP?
A. It guarantees that all of the segments arrive in the sent order
B. It slows itself down automatically when the network is congested
C. It keeps connection state at both the sender and the receiver
D. No connection establishment, so no extra RTT of handshake delay
Answer: D. No connection establishment, so no extra RTT of handshake delay
Explanation: Slide 29: UDP has no connection establishment (which can add RTT delay), no connection state, a small header, and no congestion control.

Question 11 — Bloom’s Level: Level 2: Understand
If an application needs reliable transfer over UDP (for example HTTP/3), where is the reliability added?
A. Inside the network layer
B. Inside the link layer
C. In the UDP header itself
D. At the application layer
Answer: D. At the application layer
Explanation: Slide 30: if reliable transfer is needed over UDP (e.g., HTTP/3), add the needed reliability (and congestion control) at the application layer.

Question 12 — Bloom’s Level: Level 2: Understand
What is the goal of the UDP and Internet checksum?
A. To correct any errors that happened in the transmitted segment
B. To number the segments in the sender’s byte stream
C. To detect errors (flipped bits) in the segment
D. To tell the sender how much receive-buffer space is free
Answer: C. To detect errors (flipped bits) in the segment
Explanation: Slides 36–37: goal: detect errors (i.e., flipped bits) in the transmitted segment.

Question 13 — Bloom’s Level: Level 2: Understand
What is rdt_send() in the rdt interfaces?
A. A call by rdt to transfer a packet over the unreliable channel to the receiver
B. A call made when a packet arrives at the receiver side from the channel
C. A call from above, such as the application, passing data to send to the receiver
D. A call by rdt to deliver received data up to the upper layer at the receiver
Answer: C. A call from above, such as the application, passing data to send to the receiver
Explanation: Slide 46: rdt_send() is called from above; udt_send() is called by rdt; rdt_rcv() on packet arrival; deliver_data() by rdt to the upper layer.

Question 14 — Bloom’s Level: Level 2: Understand
In a finite state machine (FSM) used to specify protocols, what determines the next state?
A. The checksum value of the previous packet that the machine received
B. In a given state, the next state is fixed by the next event
C. The round-trip time of the channel at the moment of the event
D. The order in which the designer drew the states on the diagram
Answer: B. In a given state, the next state is fixed by the next event
Explanation: Slide 47: state: when in this “state”, the next state is uniquely determined by the next event; transitions have an event and actions.

Question 15 — Bloom’s Level: Level 2: Understand
What does “stop and wait” mean?
A. The sender stops completely after it has sent a fixed number of packets
B. The receiver waits until all the packets arrive before it replies
C. The sender sends one packet and then waits for a response
D. The sender waits for a timer to fire without sending anything
Answer: C. The sender sends one packet and then waits for a response
Explanation: Slides 50 and 55: stop and wait — sender sends one packet, then waits for the receiver’s response.

Question 16 — Bloom’s Level: Level 2: Understand
What is the difference between an ACK and a NAK in rdt2.0?
A. An ACK says the packet had errors; a NAK says it was received OK
B. An ACK says the packet was OK; a NAK says it had errors
C. An ACK is sent only by the sender; a NAK is sent by the receiver
D. An ACK carries the data itself; a NAK carries only the checksum
Answer: B. An ACK says the packet was OK; a NAK says it had errors
Explanation: Slide 50: ACKs: the receiver tells the sender the packet was received OK; NAKs: the receiver tells the sender the packet had errors; the sender retransmits on NAK.

Question 17 — Bloom’s Level: Level 2: Understand
What is the “fatal flaw” of rdt2.0?
A. The receiver is unable to compute a checksum over the packet it receives
B. The sender is unable to retransmit a packet once it has been sent once
C. A corrupted ACK or NAK leaves the sender unsure what the receiver saw
D. Packets can never be duplicated, so the receiver cannot detect repeats
Answer: C. A corrupted ACK or NAK leaves the sender unsure what the receiver saw
Explanation: Slide 55: rdt2.0 has a fatal flaw: if the ACK/NAK is corrupted the sender doesn’t know what happened at the receiver and can’t just retransmit (possible duplicate).

Question 18 — Bloom’s Level: Level 2: Understand
What is the purpose of the countdown timer in rdt3.0?
A. To measure how fast the receiver delivers data to the application layer
B. To interrupt after a reasonable time so the sender can retransmit
C. To number the packets in the sequence so the receiver can order them
D. To detect bit errors in a packet that arrives at the receiver
Answer: B. To interrupt after a reasonable time so the sender can retransmit
Explanation: Slide 62: the sender waits a “reasonable” amount of time for an ACK and retransmits if none arrives; a countdown timer interrupts after that time.

Question 19 — Bloom’s Level: Level 2: Understand
What is pipelining in a reliable transfer protocol?
A. The sender waits for each ACK before it sends the next packet
B. The receiver acknowledges only the last packet of an entire transfer
C. The sender allows multiple in-flight, unacknowledged packets
D. The receiver reorders packets before it sends back any ACK at all
Answer: C. The sender allows multiple in-flight, unacknowledged packets
Explanation: Slide 70: pipelining: the sender allows multiple “in-flight”, yet-to-be-acknowledged packets.

Question 20 — Bloom’s Level: Level 2: Understand
In Go-Back-N, what does a cumulative ACK(n) mean?
A. Only packet n is acknowledged, and none that came before it
B. Packet n was lost in transit and must be sent again
C. Every packet up to and including n is acknowledged
D. Every packet after n is acknowledged, but n itself is not
Answer: C. Every packet up to and including n is acknowledged
Explanation: Slide 72: cumulative ACK: ACK(n) ACKs all packets up to, including seq # n; on receiving ACK(n) the window moves forward to begin at n+1.

Question 21 — Bloom’s Level: Level 2: Understand
What does the Selective Repeat receiver do with correctly received out-of-order packets?
A. It discards them and re-ACKs the highest in-order packet received
B. It ACKs them individually and buffers them for in-order delivery
C. It delivers them to the application as soon as each one arrives
D. It ignores them completely until a timeout happens at the sender
Answer: B. It ACKs them individually and buffers them for in-order delivery
Explanation: Slides 75 and 77: the receiver individually ACKs all correctly received packets and buffers packets, as needed, for in-order delivery.

Question 22 — Bloom’s Level: Level 2: Understand
What does a TCP sequence number count?
A. The count of segments that have been sent so far on the connection
B. The count of acknowledgements that have been received by the sender
C. The size of the receive window that the other side advertised
D. Bytes: the number of the first byte in the segment’s data
Answer: D. Bytes: the number of the first byte in the segment’s data
Explanation: Slides 83–84: the segment sequence number counts bytes of data in the bytestream (not segments); the ACK number is the seq # of the next byte expected.

Question 23 — Bloom’s Level: Level 2: Understand
What is the receive window (rwnd) in TCP?
A. The free buffer space the receiver advertises, limiting unACKed data in flight
B. The congestion window that the sender computes from the loss it observes
C. The number of segments that a router along the path is able to queue
D. The maximum segment size agreed between the hosts at connection setup
Answer: A. The free buffer space the receiver advertises, limiting unACKed data in flight
Explanation: Slides 95–100: the receiver advertises free buffer space in the rwnd field of the TCP header; the sender limits unACKed (in-flight) data to rwnd.

Question 24 — Bloom’s Level: Level 2: Understand
How does the slide distinguish congestion control from flow control?
A. Congestion: many senders too fast; flow control: one sender too fast for one receiver
B. Congestion control: one sender too fast for one receiver; flow control: many senders too fast
C. They are two names for exactly the same mechanism in the transport layer
D. Congestion control is used only by UDP, and flow control is used only by TCP
Answer: A. Congestion: many senders too fast; flow control: one sender too fast for one receiver
Explanation: Slide 110: congestion control: too many senders, sending too fast; flow control: one sender too fast for one receiver.

Question 25 — Bloom’s Level: Level 2: Understand
How does TCP’s AIMD change the sending rate?
A. It doubles the rate every RTT until the receiver’s buffer becomes full
B. It keeps a constant rate that is chosen once at connection setup
C. Adds 1 MSS per RTT until loss, then halves the rate at each loss event
D. It halves the rate every RTT and then increases it after loss occurs
Answer: C. Adds 1 MSS per RTT until loss, then halves the rate at each loss event
Explanation: Slide 124: additive increase: +1 maximum segment size every RTT until loss is detected; multiplicative decrease: cut the sending rate in half at each loss event.

Question 26 — Bloom’s Level: Level 3: Apply
Two UDP segments have the same destination port number but different source IP addresses. How does the receiving host direct them?
A. To two different sockets, one per source IP address
B. To the socket of the first sender only; the other is dropped
C. To a new socket created for each segment
D. To the same socket
Answer: D. To the same socket
Explanation: Slide 23: IP/UDP datagrams with the same dest. port #, but different source IP addresses and/or source port numbers, are directed to the same socket.

Question 27 — Bloom’s Level: Level 3: Apply
A server (port 80) receives three segments with source (IP, port) = (A, 9157), (C, 5775) and (C, 9157). How many TCP sockets do they reach?
A. One socket, because the destination port is 80
B. Two sockets, one per source IP address
C. Two sockets, one per source port number
D. Three different sockets
Answer: D. Three different sockets
Explanation: Slide 26: three segments, all destined to B, port 80, are demultiplexed to different sockets because the 4-tuples differ.

Question 28 — Bloom’s Level: Level 3: Apply
The sender transmits numbers 5 and 6 with sum 11, but the receiver gets 4 and 6 with sum 11. Does the receiver detect the error?
A. Yes: the receiver’s sum 4 + 6 = 10 differs from the sent sum 11
B. No: the sum field still reads 11, so nothing looks different to the receiver
C. No: only the second number is covered by the checksum, so the change is missed
D. Yes: because the sum field is larger than 10, which is not allowed here
Answer: A. Yes: the receiver’s sum 4 + 6 = 10 differs from the sent sum 11
Explanation: Slide 36: transmitted 5, 6, 11; received 4, 6, 11; the receiver-computed checksum (10) differs from the sender-computed one (11), so the error is detected.

Question 29 — Bloom’s Level: Level 3: Apply
In two 16-bit words, one bit flips 1→0 and another bit in the same position flips 0→1, as in the slide’s example. What happens to the Internet checksum?
A. It changes, so the receiver detects that an error occurred
B. It becomes zero, so the receiver drops the whole segment
C. It doubles in value, so the sender is told to retransmit it
D. It does not change, so the error goes undetected
Answer: D. It does not change, so the error goes undetected
Explanation: Slide 39: “Even though numbers have changed (bit flips), no change in checksum!” — weak protection.

Question 30 — Bloom’s Level: Level 3: Apply
In a stop-and-wait protocol like rdt2.1, which sequence numbers suffice?
A. Four sequence numbers, 0 to 3
B. One sequence number, 0
C. Two sequence numbers, 0 and 1
D. As many as the number of packets sent
Answer: C. Two sequence numbers, 0 and 1
Explanation: Slide 58: two seq #s (0,1) will suffice for rdt2.1.

Question 31 — Bloom’s Level: Level 3: Apply
A channel can both corrupt and lose packets. Which mechanisms does the slide say are used together in rdt3.0?
A. A checksum and NAKs only, with no sequence numbers or timer at all
B. Checksum, sequence numbers, ACKs, retransmissions and a timeout timer
C. Sequence numbers and a sliding window only, with no checksum or ACKs
D. A timer only, without any ACKs, checksum or sequence numbers
Answer: B. Checksum, sequence numbers, ACKs, retransmissions and a timeout timer
Explanation: Slides 61–62: checksum, sequence #s, ACKs and retransmissions help but are not quite enough; a countdown timer for timeout is added.

Question 32 — Bloom’s Level: Level 3: Apply
A 1 Gbps link sends 8000-bit packets. Using Dtrans = L/R, how long does it take to transmit one packet into the channel?
A. 0.8 microseconds
B. 8 microseconds
C. 80 microseconds
D. 8 milliseconds
Answer: B. 8 microseconds
Explanation: Slide 67. Steps: L = 8000 bits, R = 10^9 bits/s; Dtrans = 8000 / 10^9 = 8 × 10^-6 s = 8 microseconds.

Question 33 — Bloom’s Level: Level 3: Apply
With RTT = 30 ms and L/R = 0.008 ms, what is the stop-and-wait sender utilization, using U = (L/R) / (RTT + L/R)?
A. About 0.000027
B. About 0.00027
C. About 0.0027
D. About 0.027
Answer: B. About 0.00027
Explanation: Slide 69. Steps: U = 0.008 / (30 + 0.008) = 0.008 / 30.008 ≈ 0.00027.

Question 34 — Bloom’s Level: Level 3: Apply
A stop-and-wait sender has utilization 0.00027. If the sender pipelines 3 packets, what utilization does the slide’s argument give?
A. About 0.00009
B. About 0.00027
C. About 0.00081
D. About 0.0081
Answer: C. About 0.00081
Explanation: Slide 71: 3-packet pipelining increases utilization by a factor of 3. Steps: 3 × 0.00027 = 0.00081.

Question 35 — Bloom’s Level: Level 3: Apply
In Go-Back-N with N = 4, packets 2–5 are in the window and pkt2 times out (pkt3–5 arrived and were discarded). Which packets are resent?
A. Only packet 2 is resent by the sender
B. Packets 3, 4 and 5 only are resent now
C. All packets from 0 up through 5 are resent
D. Packets 2, 3, 4 and 5 are all resent
Answer: D. Packets 2, 3, 4 and 5 are all resent
Explanation: Slides 72 and 74: timeout(n): retransmit packet n and all higher seq # packets in the window; the slide resends pkt2, pkt3, pkt4, pkt5.

Question 36 — Bloom’s Level: Level 3: Apply
A Go-Back-N receiver has delivered up to pkt1 and receives pkt3. What does it do?
A. It buffers pkt3 and then sends back an ack3 to the sender
B. It delivers pkt3 up to the application and sends an ack3 back
C. It sends a NAK for pkt2 and keeps pkt3 for later delivery
D. It discards pkt3 and re-ACKs the highest in-order packet (ack1)
Answer: D. It discards pkt3 and re-ACKs the highest in-order packet (ack1)
Explanation: Slides 73–74: on an out-of-order packet, the receiver discards (or buffers, an implementation decision) and re-ACKs the highest in-order seq #; the slide shows “receive pkt3, discard, (re)send ack1”.

Question 37 — Bloom’s Level: Level 3: Apply
In the same situation with Selective Repeat, which packets does the sender resend when pkt2 times out?
A. Packets 2, 3, 4 and 5
B. Only packet 2
C. Packets 3, 4 and 5
D. No packet, because the receiver buffered 3–5
Answer: B. Only packet 2
Explanation: Slides 75 and 78: timeout retransmits the single unACKed packet associated with the timeout (“send pkt2, but not 3, 4, 5”).

Question 38 — Bloom’s Level: Level 3: Apply
In the TCP telnet example, Host A sends Seq = 42 with one byte of data (‘C’). What ACK number does Host B’s reply carry?
A. 42
B. 41
C. 80
D. 43
Answer: D. 43
Explanation: Slide 85 (and notes): B replies Seq = 79, ACK = 43; the ACK number is the sequence number of the next byte expected.

Question 39 — Bloom’s Level: Level 3: Apply
TCP’s EstimatedRTT is 100 ms and a new SampleRTT is 140 ms. With α = 0.125, what is the new EstimatedRTT?
A. 100 ms
B. 105 ms
C. 120 ms
D. 140 ms
Answer: B. 105 ms
Explanation: Slide 87. Steps: (1 − 0.125) × 100 + 0.125 × 140 = 87.5 + 17.5 = 105 ms.

Question 40 — Bloom’s Level: Level 3: Apply
If EstimatedRTT = 100 ms and DevRTT = 10 ms, what is TCP’s TimeoutInterval?
A. 104 ms
B. 110 ms
C. 140 ms
D. 400 ms
Answer: C. 140 ms
Explanation: Slide 88. Steps: TimeoutInterval = EstimatedRTT + 4 × DevRTT = 100 + 4 × 10 = 140 ms.

Question 41 — Bloom’s Level: Level 3: Apply
DevRTT is 8 ms, |SampleRTT − EstimatedRTT| = 40 ms and β = 0.25. What is the new DevRTT?
A. 10 ms
B. 16 ms
C. 24 ms
D. 32 ms
Answer: B. 16 ms
Explanation: Slide 88: DevRTT = (1 − β) × DevRTT + β × |SampleRTT − EstimatedRTT|. Steps: 0.75 × 8 + 0.25 × 40 = 6 + 10 = 16 ms.

Question 42 — Bloom’s Level: Level 3: Apply
A TCP receiver gets an in-order segment while one other in-order segment has an ACK pending. What does it do, per the ACK generation table?
A. It immediately sends one cumulative ACK for both segments
B. It waits up to 500 ms for yet another segment to arrive
C. It sends a duplicate ACK for the earlier segment only
D. It discards the new segment and sends no ACK at all
Answer: A. It immediately sends one cumulative ACK for both segments
Explanation: Slide 90: arrival of an in-order segment while another has ACK pending → immediately send a single cumulative ACK, ACKing both in-order segments.

Question 43 — Bloom’s Level: Level 3: Apply
Host A sends 8 bytes of data with Seq = 92. What ACK number does B return after receiving them?
A. 100
B. 92
C. 99
D. 101
Answer: A. 100
Explanation: Slide 91: Seq = 92, 8 bytes of data → ACK = 100 (the next byte expected).

Question 44 — Bloom’s Level: Level 3: Apply
A Reno sender with cwnd = 40 MSS detects loss by triple duplicate ACK. What does the slide say happens to its sending rate?
A. Cut in half, to 20 MSS
B. Cut all the way down to 1 MSS
C. Increased by one to 41 MSS
D. Doubled to 80 MSS
Answer: A. Cut in half, to 20 MSS
Explanation: Slide 125: multiplicative decrease: cut in half on loss detected by triple duplicate ACK (TCP Reno); cut to 1 MSS on timeout (TCP Tahoe).

Question 45 — Bloom’s Level: Level 3: Apply
Using TCP rate ≈ cwnd / RTT, what cwnd (in 1500-byte segments) is needed for 1 Gbps with RTT = 100 ms?
A. About 833 segments
B. About 8,333 segments
C. About 83,333 segments
D. About 833,333 segments
Answer: B. About 8,333 segments
Explanation: Slides 126 and 154. Steps: cwnd = rate × RTT = 10^9 bits/s × 0.1 s = 10^8 bits = 12.5 × 10^6 bytes; 12.5 × 10^6 / 1500 ≈ 8,333 segments (the slide gives 83,333 for 10 Gbps).

Question 46 — Bloom’s Level: Level 3: Apply
A connection starts slow start with cwnd = 1 MSS and doubles cwnd every RTT. What is cwnd after 4 RTTs, assuming no loss?
A. 4 MSS
B. 5 MSS
C. 8 MSS
D. 16 MSS
Answer: D. 16 MSS
Explanation: Slide 127. Steps: 1 → 2 → 4 → 8 → 16 MSS after 4 RTTs.

Question 47 — Bloom’s Level: Level 3: Apply
In slow start, a timeout occurs when cwnd = 24 MSS. According to the summary FSM, what are ssthresh and cwnd afterwards?
A. ssthresh = 12 MSS and cwnd = 1 MSS
B. ssthresh = 24 MSS and cwnd = 12 MSS
C. ssthresh = 1 MSS and cwnd = 12 MSS
D. ssthresh = 12 MSS and cwnd = 24 MSS
Answer: A. ssthresh = 12 MSS and cwnd = 1 MSS
Explanation: Slide 129: on timeout, ssthresh = cwnd/2, cwnd = 1 MSS, dupACKcount = 0, retransmit the missing segment.

Question 48 — Bloom’s Level: Level 3: Apply
Five TCP sessions share a bottleneck link of 100 Mbps. What average rate should each get under TCP’s fairness goal?
A. 5 Mbps
B. 20 Mbps
C. 50 Mbps
D. 100 Mbps
Answer: B. 20 Mbps
Explanation: Slide 137: if K TCP sessions share a bottleneck of bandwidth R, each should have average rate R/K. Steps: 100 / 5 = 20 Mbps.

Question 49 — Bloom’s Level: Level 3: Apply
A link of rate R already carries 9 TCP connections. A new application opens 1 TCP connection. What rate does it get?
A. R/9
B. R/2
C. R
D. R/10
Answer: D. R/10
Explanation: Slide 139: with 9 existing connections, a new app that asks for 1 TCP gets R/10.

Question 50 — Bloom’s Level: Level 3: Apply
Ignoring slow start, loss occurs at window size W = 100,000 bytes and RTT = 200 ms. What is the average TCP throughput, using ¾ W / RTT?
A. 250,000 bytes/s
B. 375,000 bytes/s
C. 500,000 bytes/s
D. 750,000 bytes/s
Answer: B. 375,000 bytes/s
Explanation: Slide 153. Steps: average throughput = (3/4 × 100,000 bytes) / 0.2 s = 75,000 / 0.2 = 375,000 bytes/s.

Question 51 — Bloom’s Level: Level 4: Analyze
Which pairing of analogy element and Internet element is correct in the household analogy?
A. Hosts = kids; processes = houses; transport protocol = postal service
B. Hosts = houses; processes = kids; transport protocol = Ann and Bill
C. Hosts = houses; processes = letters; transport protocol = kids
D. Hosts = Ann and Bill; processes = houses; transport protocol = envelopes
Answer: B. Hosts = houses; processes = kids; transport protocol = Ann and Bill
Explanation: Slide 5: hosts = houses, processes = kids, app messages = letters, transport protocol = Ann and Bill who demux to in-house siblings, network-layer protocol = postal service.

Question 52 — Bloom’s Level: Level 4: Analyze
Which statement best captures how the transport layer relates to the network layer?
A. The transport layer replaces the network layer’s services entirely
B. The transport layer relies on, and enhances, the network layer’s services
C. The transport layer works independently of the network layer’s services
D. The network layer relies on the transport layer’s services
Answer: B. The transport layer relies on, and enhances, the network layer’s services
Explanation: Slide 6: the transport layer relies on, enhances, network layer services.

Question 53 — Bloom’s Level: Level 4: Analyze
Which comparison of TCP and UDP is supported by the slides?
A. TCP is unordered, while UDP delivers every byte in order to the app
B. UDP offers congestion control, while TCP leaves it to the application
C. TCP offers connection setup and flow control; UDP offers neither
D. Both protocols offer delay and bandwidth guarantees to every flow
Answer: C. TCP offers connection setup and flow control; UDP offers neither
Explanation: Slide 9: TCP: reliable in-order delivery, congestion control, flow control, connection setup; UDP: unreliable, unordered delivery; delay and bandwidth guarantees are not available.

Question 54 — Bloom’s Level: Level 4: Analyze
How does connectionless (UDP) demultiplexing differ from connection-oriented (TCP) demultiplexing?
A. UDP uses only the destination port; TCP uses all four tuple values
B. UDP uses the whole 4-tuple; TCP uses only the destination port
C. Both protocols use only the source IP address to demultiplex
D. UDP uses the checksum; TCP uses the sequence number instead
Answer: A. UDP uses only the destination port; TCP uses all four tuple values
Explanation: Slides 23, 25 and 27: UDP: destination port number only; TCP: source/destination IP addresses and port numbers.

Question 55 — Bloom’s Level: Level 4: Analyze
Why can UDP keep sending at full speed during congestion while TCP cannot?
A. UDP has no congestion control, so it can send as fast as desired
B. UDP uses a larger congestion window than TCP does at all times
C. UDP segments are never queued at any router along the path
D. UDP gets explicit rate feedback from the routers on the path
Answer: A. UDP has no congestion control, so it can send as fast as desired
Explanation: Slide 29: UDP has no congestion control — it can blast away as fast as desired and can function in the face of congestion.

Question 56 — Bloom’s Level: Level 4: Analyze
What makes the Internet checksum “weak protection”?
A. Compensating bit flips can leave the sum unchanged
B. It covers only the destination port, leaving the data unprotected
C. It uses 8-bit integers whose sums overflow far too often
D. It is never computed by the receiver when a segment arrives
Answer: A. Compensating bit flips can leave the sum unchanged
Explanation: Slides 37 and 39: the checksum is a sum of 16-bit integers; bit flips can leave the sum unchanged, so errors may go undetected.

Question 57 — Bloom’s Level: Level 4: Analyze
Why does the complexity of a reliable data transfer protocol depend strongly on the underlying channel?
A. The protocol’s complexity depends only on the size of the application’s data
B. The more the channel can corrupt, lose or reorder data, the more the protocol must handle
C. A reliable protocol is equally complex over any underlying channel it runs on
D. Channel properties affect only the length of the checksum field in packets
Answer: B. The more the channel can corrupt, lose or reorder data, the more the protocol must handle
Explanation: Slide 44: complexity will depend (strongly) on characteristics of the unreliable channel (lose, corrupt, reorder data?).

Question 58 — Bloom’s Level: Level 4: Analyze
Why can the sender and receiver not simply “see” each other’s state?
A. They share one memory that the network updates for both of them in turn
B. The checksum in each packet reveals the receiver’s state to the sender
C. Each learns of the other only through messages, as if a curtain separated them
D. Routers copy the receiver’s state across to the sender along the path
Answer: C. Each learns of the other only through messages, as if a curtain separated them
Explanation: Slides 45 and 52 (notes): sender and receiver don’t know each other’s state unless it is communicated via a message — that is why a protocol is needed.

Question 59 — Bloom’s Level: Level 4: Analyze
Which mechanisms are added when moving from rdt1.0 (perfect channel) to rdt2.0 (bit errors)?
A. Sequence numbers and a timeout timer for lost packets
B. A window of several consecutive packets in flight
C. Connection setup together with flow control for the receiver
D. A checksum, ACKs/NAKs and retransmission on NAK
Answer: D. A checksum, ACKs/NAKs and retransmission on NAK
Explanation: Slides 48–50: rdt1.0 assumes a reliable channel; rdt2.0 adds a checksum to detect errors, ACKs/NAKs for feedback and retransmission on NAK.

Question 60 — Bloom’s Level: Level 4: Analyze
Why are sequence numbers added in rdt2.1?
A. To let the receiver correct the bit errors it finds inside a packet it gets
B. To remove the need for any checksum on the packets that the sender sends
C. To allow several packets to be in flight before the sender gets an ACK
D. A garbled ACK/NAK forces a retransmission, so the receiver must discard duplicates
Answer: D. A garbled ACK/NAK forces a retransmission, so the receiver must discard duplicates
Explanation: Slide 55: the sender retransmits if the ACK/NAK is corrupted, adds a sequence number to each packet, and the receiver discards duplicate packets.

Question 61 — Bloom’s Level: Level 4: Analyze
How does rdt2.2 differ from rdt2.1?
A. NAK-free: ACK the last good packet with its number; a duplicate ACK acts as a NAK
B. It adds a timer so that the sender can handle the loss of whole packets
C. It allows several packets to be in flight before the first ACK returns
D. It drops the checksum from packets since the ACKs carry the same information
Answer: A. NAK-free: ACK the last good packet with its number; a duplicate ACK acts as a NAK
Explanation: Slide 59: rdt2.2 has the same functionality as rdt2.1 using ACKs only; a duplicate ACK at the sender results in the same action as a NAK. TCP uses this approach.

Question 62 — Bloom’s Level: Level 4: Analyze
In rdt3.0, why does a premature timeout (delayed ACK) not break the protocol?
A. The receiver delivers both copies to the application, which discards one
B. The retransmission is a duplicate, which sequence numbers already handle
C. The sender never retransmits when an ACK is merely delayed on the way
D. The timer is stopped automatically at the receiver once it sends an ACK
Answer: B. The retransmission is a duplicate, which sequence numbers already handle
Explanation: Slide 62: if the packet or ACK is just delayed, the retransmission will be a duplicate, but sequence numbers already handle this; the receiver must specify the seq # of the packet being ACKed.

Question 63 — Bloom’s Level: Level 4: Analyze
Why does rdt3.0 perform poorly on a fast long-distance link?
A. The checksum takes longer to compute than the packet takes to transmit
B. Sequence numbers 0 and 1 overflow when the link rate is so high
C. The receiver cannot buffer packets that arrive at such a high rate
D. The sender is busy only a tiny part of each RTT, limiting channel use
Answer: D. The sender is busy only a tiny part of each RTT, limiting channel use
Explanation: Slides 67–69: with L/R = 0.008 ms and RTT = 30 ms, utilization ≈ 0.00027; the protocol limits performance of the underlying infrastructure.

Question 64 — Bloom’s Level: Level 4: Analyze
How do Go-Back-N and Selective Repeat differ in timers and retransmissions?
A. GBN: a timer per packet, resend one; SR: one timer, resend n and all higher
B. Both resend only the single packet that timed out, with one timer each
C. Neither protocol uses timers; both rely only on duplicate ACKs from the receiver
D. GBN: one timer, resend n and higher; SR: a timer per packet, resend one
Answer: D. GBN: one timer, resend n and higher; SR: a timer per packet, resend one
Explanation: Slides 72 and 75: GBN: timer for the oldest in-flight packet, retransmit n and all higher; SR: a timer for each unACKed packet, retransmit the single packet.

Question 65 — Bloom’s Level: Level 4: Analyze
How do the receivers of Go-Back-N and Selective Repeat differ in buffering?
A. GBN buffers every out-of-order packet, while SR discards each one it gets
B. GBN may discard out-of-order packets and re-ACK; SR buffers and ACKs each
C. Both always discard out-of-order packets and re-ACK the last in-order one
D. Both always buffer out-of-order packets without sending any ACK for them
Answer: B. GBN may discard out-of-order packets and re-ACK; SR buffers and ACKs each
Explanation: Slides 73, 75 and 149: GBN receiver: out-of-order packets can be discarded and the highest in-order seq # is re-ACKed; SR buffers and individually ACKs.

Question 66 — Bloom’s Level: Level 4: Analyze
In the Selective Repeat dilemma with sequence numbers 0–3 and window size 3, why is scenario (b) a problem?
A. The receiver cannot see the sender and acts identically, so it may take a retransmitted pkt0 as new
B. The receiver’s window is larger than the sender’s, so it accepts extra packets
C. The sender’s timer expires before the first packet has been sent at all
D. The receiver discards every packet that carries sequence number 0 on arrival
Answer: A. The receiver cannot see the sender and acts identically, so it may take a retransmitted pkt0 as new
Explanation: Slides 79–80: receiver behavior is identical in both cases; in (b) it “will accept packet with seq number 0” — something’s (very) wrong.

Question 67 — Bloom’s Level: Level 4: Analyze
What are the two consequences of setting TCP’s timeout too short or too long?
A. Too short: slow reaction to loss; too long: premature timeouts and extra retransmissions
B. Too short: the window shrinks to zero; too long: ACKs are never sent back
C. Too short: premature timeouts and extra retransmissions; too long: slow reaction to loss
D. Neither a too-short nor a too-long timeout has any effect on performance
Answer: C. Too short: premature timeouts and extra retransmissions; too long: slow reaction to loss
Explanation: Slide 86: too short: premature timeout, unnecessary retransmissions; too long: slow reaction to segment loss.

Question 68 — Bloom’s Level: Level 4: Analyze
Why does the sender treat three duplicate ACKs as a sign of loss in fast retransmit?
A. They show that the receiver’s buffer is full and cannot take more data
B. They prove for certain that the whole network is congested right now
C. They mean the checksum failed three times in a row on the receiver side
D. Three segments arrived after a missing one, so it is likely lost and is resent
Answer: D. Three segments arrived after a missing one, so it is likely lost and is resent
Explanation: Slide 93: receipt of three duplicate ACKs indicates 3 segments received after a missing segment; the unACKed segment with the smallest seq # is resent.

Question 69 — Bloom’s Level: Level 4: Analyze
Which pairing of causes correctly separates flow control from congestion control?
A. Flow control: router queues overflow; congestion control: a receiver’s buffer overflows
B. Both concern only the buffer space that is available at the receiver
C. Flow control: receiver’s buffer may overflow; congestion: router queues overflow
D. Both concern only the length of the queues that are held inside routers
Answer: C. Flow control: receiver’s buffer may overflow; congestion: router queues overflow
Explanation: Slides 95 and 110: flow control prevents one sender from overflowing a receiver’s buffer; congestion: too many sources sending too much too fast for the network (delays, buffer overflow at routers).

Question 70 — Bloom’s Level: Level 4: Analyze
In congestion scenario 2, why do un-needed retransmissions lower the maximum achievable throughput?
A. The link carries several copies of one packet, wasting capacity
B. Routers slow down their forwarding whenever they see a duplicate
C. Receivers refuse to ACK any duplicate packet that they receive
D. The sender’s window shrinks to zero after one unneeded copy
Answer: A. The link carries several copies of one packet, wasting capacity
Explanation: Slides 116–117: premature timeouts send two copies, both delivered; the “wasted” capacity decreases the maximum achievable throughput.

Question 71 — Bloom’s Level: Level 4: Analyze
In congestion scenario 3, what additional cost is shown when a packet is dropped at a downstream router?
A. Only the buffer in the downstream router that dropped the packet is wasted
B. Only the receiver’s buffer space, which is never used for that packet, is wasted
C. Upstream capacity and buffering used for that packet were wasted
D. Nothing is wasted at all, because the dropped packet will be retransmitted
Answer: C. Upstream capacity and buffering used for that packet were wasted
Explanation: Slide 119: when a packet is dropped, any upstream transmission capacity and buffering used for that packet was wasted.

Question 72 — Bloom’s Level: Level 4: Analyze
How do end-end congestion control and network-assisted congestion control differ?
A. End-end uses direct router feedback; network-assisted uses observed loss only
B. Both infer congestion only from the size of the receiver’s buffer space
C. Both are used only by UDP, which has no other congestion mechanism
D. End-end infers congestion from loss and delay (TCP); network-assisted uses router feedback (ECN)
Answer: D. End-end infers congestion from loss and delay (TCP); network-assisted uses router feedback (ECN)
Explanation: Slides 121–122: end-end: no explicit feedback, inferred from loss and delay (TCP); network-assisted: routers provide direct feedback (TCP ECN, ATM, DECbit).

Question 73 — Bloom’s Level: Level 4: Analyze
How do the two loss signals differ in their effect on the sending rate, in the slide’s description of AIMD?
A. Triple duplicate ACK: rate halved; timeout: rate cut to 1 MSS
B. Triple duplicate ACK: cut to 1 MSS; timeout: rate halved on the next RTT
C. Both loss signals leave the sending rate completely unchanged afterwards
D. Both loss signals cause the sender to double its rate in the next RTT
Answer: A. Triple duplicate ACK: rate halved; timeout: rate cut to 1 MSS
Explanation: Slide 125: multiplicative decrease: cut in half on triple duplicate ACK (TCP Reno); cut to 1 MSS when loss is detected by timeout (TCP Tahoe).

Question 74 — Bloom’s Level: Level 4: Analyze
What is the difference between TCP slow start and congestion avoidance, and when does TCP switch?
A. Slow start grows cwnd linearly, avoidance exponentially; the switch is at 1 MSS
B. Both phases grow cwnd exponentially; the switch is made when ssthresh equals 1
C. Slow start grows cwnd exponentially, avoidance linearly; switch at ssthresh
D. Slow start halves cwnd each RTT, while avoidance doubles it each RTT instead
Answer: C. Slow start grows cwnd exponentially, avoidance linearly; switch at ssthresh
Explanation: Slides 127–128: slow start doubles cwnd each RTT; switch to linear when cwnd reaches 1/2 of its value before the timeout (ssthresh = cwnd/2 on loss).

Question 75 — Bloom’s Level: Level 4: Analyze
How does TCP CUBIC change the way it ramps back to the old rate Wmax after a loss, compared with classic TCP?
A. It ramps up fast at first, then approaches Wmax more slowly
B. It ramps up slowly at first, then jumps straight back to Wmax
C. It ignores Wmax altogether and restarts its window from 1 MSS
D. It increases linearly by 1 MSS per RTT all the way back up
Answer: A. It ramps up fast at first, then approaches Wmax more slowly
Explanation: Slides 130–131: after halving on loss, CUBIC initially ramps to Wmax faster, then approaches more slowly: larger increases far from K, smaller (cautious) increases near K.

Question 76 — Bloom’s Level: Level 5: Evaluate
A team builds a streaming-video app that tolerates some loss but is sensitive to rate. Evaluate the choice of UDP.
A. Reasonable: streaming multimedia is a listed UDP use (loss tolerant, rate sensitive)
B. Unreasonable: UDP always guarantees delivery of every frame sent
C. Unreasonable: UDP is unable to carry any audio or video at all
D. Reasonable only because UDP gives bandwidth guarantees to a flow
Answer: A. Reasonable: streaming multimedia is a listed UDP use (loss tolerant, rate sensitive)
Explanation: Slide 30: UDP use: streaming multimedia apps (loss tolerant, rate sensitive); slide 139: multimedia apps often use UDP to send at a constant rate.

Question 77 — Bloom’s Level: Level 5: Evaluate
A developer says that anything needing reliable transfer cannot be built on UDP. Judge this claim.
A. Incorrect: reliability and congestion control can be added in the application, as HTTP/3 does
B. Correct: UDP forbids any retransmission of lost data at all layers above it
C. Correct: reliability can be added only inside the network layer of the stack
D. Incorrect: because UDP already gives reliable, in-order delivery to every application
Answer: A. Incorrect: reliability and congestion control can be added in the application, as HTTP/3 does
Explanation: Slide 30 and 40: build additional functionality on top of UDP in the application layer (e.g., HTTP/3).

Question 78 — Bloom’s Level: Level 5: Evaluate
A colleague says that if the receiver’s computed checksum equals the checksum field, the segment is certainly error-free. Judge this claim.
A. Supported: equal checksums prove that the whole segment arrived intact
B. Not supported: equal means no error was detected, but errors may still exist
C. Supported: a matching checksum also corrects any bits that were flipped
D. Not supported: because the receiver never computes a checksum on arrival
Answer: B. Not supported: equal means no error was detected, but errors may still exist
Explanation: Slides 37 and 39: equal — no error detected, but maybe errors nonetheless; bit flips can leave the checksum unchanged.

Question 79 — Bloom’s Level: Level 5: Evaluate
A designer plans to ship rdt2.0 unchanged over a channel that can flip bits in ACKs and NAKs. Evaluate.
A. Safe: a corrupted ACK or NAK is always detected and silently ignored by the sender
B. Risky: a corrupted ACK/NAK leaves the sender unsure, so a retransmission may duplicate data
C. Safe: the receiver can repair a corrupted ACK by itself before it is sent
D. Risky only because ACKs and NAKs travel too slowly across the channel
Answer: B. Risky: a corrupted ACK/NAK leaves the sender unsure, so a retransmission may duplicate data
Explanation: Slide 55: rdt2.0 has a fatal flaw: if the ACK/NAK is corrupted the sender doesn’t know what happened and can’t just retransmit (possible duplicate).

Question 80 — Bloom’s Level: Level 5: Evaluate
A designer argues that a stop-and-wait protocol needs many sequence numbers to be safe. Judge this view.
A. Correct: the sequence-number range must equal the number of packets
B. Correct: the range must equal the window size that is used
C. Not needed: two sequence numbers (0 and 1) suffice
D. Not needed: because stop-and-wait uses no sequence numbers at all
Answer: C. Not needed: two sequence numbers (0 and 1) suffice
Explanation: Slide 58: two seq. #s (0,1) will suffice.

Question 81 — Bloom’s Level: Level 5: Evaluate
A student says checksums, sequence numbers, ACKs and retransmissions alone are enough once packets can be lost. Judge this.
A. Enough: loss cannot occur at all once ACKs have been added
B. Enough: sequence numbers alone are able to prevent any packet loss
C. Not enough: because retransmissions are forbidden in such protocols
D. Not enough: they help, but a timeout timer is also needed
Answer: D. Not enough: they help, but a timeout timer is also needed
Explanation: Slide 61: checksum, sequence #s, ACKs and retransmissions will be of help … but not quite enough; slide 62 adds the timeout.

Question 82 — Bloom’s Level: Level 5: Evaluate
An engineer sets rdt3.0’s timer very short. Which consequence is supported by the slides?
A. Packets are lost permanently because duplicates break the protocol’s state
B. The sender can no longer detect corrupted ACKs after a timeout occurs
C. The receiver stops sending ACKs whenever it sees a repeated packet
D. Premature timeouts cause duplicates that sequence numbers handle, but waste capacity
Answer: D. Premature timeouts cause duplicates that sequence numbers handle, but waste capacity
Explanation: Slides 62 and 66 (and 86): a delayed ACK causes a retransmission that is a duplicate; sequence numbers handle it; too short a timeout gives unnecessary retransmissions.

Question 83 — Bloom’s Level: Level 5: Evaluate
A company plans to use stop-and-wait over a 1 Gbps link with RTT = 30 ms. Evaluate the plan.
A. Good: stop-and-wait uses most of the link’s capacity on such a long path
B. Good: it reaches the highest utilization of all the rdt versions shown
C. Poor: utilization is about 0.00027, so the protocol limits the channel
D. Poor: because stop-and-wait can never detect that a packet was lost
Answer: C. Poor: utilization is about 0.00027, so the protocol limits the channel
Explanation: Slide 69: “rdt 3.0 protocol performance stinks! Protocol limits performance of underlying infrastructure (channel)” with U ≈ 0.00027.

Question 84 — Bloom’s Level: Level 5: Evaluate
A team proposes pipelining 3 packets instead of stop-and-wait. Which judgment is best supported?
A. Utilization stays the same, and no buffering is needed at either end
B. Utilization falls, because more packets are in flight at the same time
C. Utilization rises 3×, but sequence numbers need a larger range and buffering
D. Only the receiver changes, and sequence numbers stay at just 0 and 1
Answer: C. Utilization rises 3×, but sequence numbers need a larger range and buffering
Explanation: Slides 70–71: pipelining increases utilization (3 packets: ×3); the range of sequence numbers must be increased, with buffering at sender and/or receiver.

Question 85 — Bloom’s Level: Level 5: Evaluate
Judge Go-Back-N’s choice to let the receiver discard out-of-order packets.
A. It keeps the receiver simple, but the sender must resend the discarded packets
B. It lets the receiver deliver packets out of order with no penalty at all
C. It removes the need for ACKs, since the receiver never sees gaps
D. It makes the sender’s window unnecessary, since only one packet is ever sent
Answer: A. It keeps the receiver simple, but the sender must resend the discarded packets
Explanation: Slides 73 and 149: the GBN receiver needs only to remember expectedseqnum/rcv_base; discarded out-of-order packets mean no receiver buffering, and the sender resends them after a timeout.

Question 86 — Bloom’s Level: Level 5: Evaluate
A designer uses sequence numbers 0–3 and a window of size 3 in Selective Repeat. Judge this design using the dilemma slide.
A. Sound: any window up to the whole sequence-number range is safe to use
B. Flawed: the receiver cannot tell a retransmitted pkt0 from a new pkt0
C. Sound: Selective Repeat never reuses a sequence number within one transfer
D. Flawed: because a receiver’s window must always be smaller than one packet
Answer: B. Flawed: the receiver cannot tell a retransmitted pkt0 from a new pkt0
Explanation: Slides 79–80: with seq #s 0–3 and window size 3, scenario (b) shows the receiver accepting a retransmitted packet as new — “something’s (very) wrong!”

Question 87 — Bloom’s Level: Level 5: Evaluate
A student claims that TCP preserves message boundaries between application writes. Judge the claim.
A. Correct: TCP numbers whole messages and always keeps their boundaries
B. Correct: each application write becomes exactly one segment on the wire
C. Incorrect: TCP is unordered, so it has no boundaries to keep
D. Incorrect: TCP gives a reliable in-order byte stream with no message boundaries
Answer: D. Incorrect: TCP gives a reliable in-order byte stream with no message boundaries
Explanation: Slide 82: reliable, in-order byte stream: no “message boundaries”; slide 83: sequence numbers count bytes, not segments.

Question 88 — Bloom’s Level: Level 5: Evaluate
An engineer sets TCP’s timeout equal to EstimatedRTT with no safety margin. Judge this setting.
A. Poor: samples vary, so timeouts would be premature; TCP adds 4 × DevRTT
B. Good: it is the shortest possible value that can still detect a loss
C. Good: DevRTT is never needed for any path, however much RTT varies
D. Poor: because EstimatedRTT is always smaller than every single sample
Answer: A. Poor: samples vary, so timeouts would be premature; TCP adds 4 × DevRTT
Explanation: Slides 86 and 88: the timeout must be longer than RTT but RTT varies; TimeoutInterval = EstimatedRTT + 4 × DevRTT, with a larger margin when variation is large.

Question 89 — Bloom’s Level: Level 5: Evaluate
A designer wants a larger safety margin when RTT samples vary a lot. Which approach does TCP take?
A. Subtracting DevRTT from EstimatedRTT to get a tighter timeout value
B. Setting the timeout to the smallest SampleRTT that has been seen so far
C. Using one fixed timeout of 500 ms for every connection on every path
D. Adding 4 × DevRTT, where DevRTT tracks SampleRTT’s deviation
Answer: D. Adding 4 × DevRTT, where DevRTT tracks SampleRTT’s deviation
Explanation: Slide 88: large variation in EstimatedRTT: want a larger safety margin; TimeoutInterval = EstimatedRTT + 4 × DevRTT.

Question 90 — Bloom’s Level: Level 5: Evaluate
A sender keeps waiting for a timeout after receiving the original ACK plus three duplicate ACKs for the same data. Evaluate this behavior.
A. Correct: only a timeout can ever reveal that a segment has been lost
B. Wasteful: fast retransmit would resend the oldest unACKed segment at once
C. Correct: duplicate ACKs should always be ignored by the sending side
D. Wasteful: because the sender should resend every unACKed segment at once
Answer: B. Wasteful: fast retransmit would resend the oldest unACKed segment at once
Explanation: Slide 93: upon three duplicate ACKs, resend the unACKed segment with the smallest seq #; likely lost, so don’t wait for timeout.

Question 91 — Bloom’s Level: Level 5: Evaluate
Judge the claim that a two-way handshake always works to establish a connection.
A. Correct: two messages are always enough for both sides to agree on state
B. Correct: no problem arises even when some of the messages get lost
C. Incorrect: delays, retransmissions and reordering can leave half-open connections
D. Incorrect: because a two-way handshake in fact needs exactly three messages
Answer: C. Incorrect: delays, retransmissions and reordering can leave half-open connections
Explanation: Slides 102–105: variable delays, retransmitted messages and reordering; the scenarios show a half-open connection and duplicate data accepted.

Question 92 — Bloom’s Level: Level 5: Evaluate
A student claims that the client’s final ACK in TCP’s 3-way handshake is unnecessary. Judge this claim.
A. Supported: the server is already sure the client is live after the SYN
B. Supported: the final ACK only ever acknowledges data from the server
C. Not supported: ACK(y) tells the server the client is live and may carry data
D. Not supported: because that ACK must carry the server’s port number
Answer: C. Not supported: ACK(y) tells the server the client is live and may carry data
Explanation: Slide 106: received ACK(y) indicates the client is live; the client’s ACK for the SYNACK may contain client-to-server data.

Question 93 — Bloom’s Level: Level 5: Evaluate
A manager proposes enlarging the receiver’s buffer to fix network congestion. Judge this proposal.
A. Correct: a larger receiver buffer removes the queueing inside routers
B. Correct: congestion control and flow control are really the same problem
C. Misdirected: because receiver buffers can never be changed in any way
D. Misdirected: flow control covers one receiver; congestion involves router queues
Answer: D. Misdirected: flow control covers one receiver; congestion involves router queues
Explanation: Slide 110: congestion control: too many senders, sending too fast; flow control: one sender too fast for one receiver.

Question 94 — Bloom’s Level: Level 5: Evaluate
Evaluate the claim that a flow can raise its throughput above the link capacity by sending faster.
A. Incorrect: throughput can never exceed capacity, and delay grows near capacity
B. Correct: sending faster always raises throughput without any limit
C. Correct: extra packets are simply carried in parallel on the same link
D. Incorrect: because throughput is always zero once a link is in use
Answer: A. Incorrect: throughput can never exceed capacity, and delay grows near capacity
Explanation: Slide 120: throughput can never exceed capacity; delay increases as capacity is approached; loss and un-needed duplicates decrease effective throughput.

Question 95 — Bloom’s Level: Level 5: Evaluate
Why does the slide consider AIMD a good choice despite its sawtooth behavior?
A. It never causes a packet loss at any router along any path
B. It keeps every connection at exactly the same window size at all times
C. It is distributed and asynchronous, and shown to optimize flow rates network-wide
D. It needs explicit rate feedback from every router along the path
Answer: C. It is distributed and asynchronous, and shown to optimize flow rates network-wide
Explanation: Slide 125: AIMD — a distributed, asynchronous algorithm — has been shown to optimize congested flow rates network wide and have desirable stability properties.

Question 96 — Bloom’s Level: Level 5: Evaluate
A critic says TCP CUBIC is a niche protocol. Which evidence from the slides refutes this?
A. It is used only on Google’s own internal backbone network
B. It has replaced UDP in every one of the modern applications
C. It is the default in Linux and popular with Web servers
D. It is used only inside data center networks and nowhere else
Answer: C. It is the default in Linux and popular with Web servers
Explanation: Slide 131: TCP CUBIC is the default in Linux, the most popular TCP for popular Web servers (BBR, a delay-based TCP, is deployed on Google’s internal backbone, slide 135).

Question 97 — Bloom’s Level: Level 5: Evaluate
A designer wants a TCP flow to avoid filling the bottleneck queue. Which approach in the slides supports this goal?
A. Delay-based control: keep the rate just high enough to keep the bottleneck busy
B. Increase the rate until loss occurs, then halve it, as classic TCP does
C. Open many parallel connections so as to claim a bigger share of capacity
D. Disable congestion control and send as fast as the sender possibly can
Answer: A. Delay-based control: keep the rate just high enough to keep the bottleneck busy
Explanation: Slides 132–134: the goal is to keep the end-end path just full but not fuller; delay-based approaches use RTTmin and measured throughput (cwnd/RTTmin) to do this.

Question 98 — Bloom’s Level: Level 5: Evaluate
Which criticism of loss-based TCP (classic, CUBIC) is supported by the bottleneck-link slides?
A. It never manages to fill the bottleneck link, even when it is idle
B. It reduces its RTT as its sending rate rises over the connection
C. It requires every router to mark packets before it can send at all
D. It keeps a queue at the bottleneck that is rarely empty and sometimes overflows
Answer: D. It keeps a queue at the bottleneck that is rarely empty and sometimes overflows
Explanation: Slides 132–133: TCP increases the sending rate until loss occurs at the bottleneck link; the packet queue is almost never empty and sometimes overflows; goal: keep the pipe just full, but not fuller.

Question 99 — Bloom’s Level: Level 5: Evaluate
A student concludes that TCP is always fair to competing flows. Judge this conclusion.
A. Correct: TCP is fair under every condition the slides describe
B. Overstated: TCP is fair only under idealized assumptions; UDP or parallel flows take more
C. Correct: the Internet polices fairness strictly between all competing flows
D. Overstated: because TCP is in fact never fair to any competing flow
Answer: B. Overstated: TCP is fair only under idealized assumptions; UDP or parallel flows take more
Explanation: Slides 138–139: yes under idealized assumptions (same RTT, fixed number of sessions in congestion avoidance); there is no “Internet police”; parallel connections get a larger share.

Question 100 — Bloom’s Level: Level 5: Evaluate
A team claims QUIC offers no benefit over HTTP/2 over TCP. Judge this claim.
A. Correct: both QUIC and TCP with TLS need exactly two serial handshakes
B. Correct: QUIC runs in the network layer and so cannot gain anything
C. Incorrect: because QUIC is just a replacement for UDP in the kernel
D. Incorrect: QUIC uses one handshake and streams that avoid HOL blocking
Answer: D. Incorrect: QUIC uses one handshake and streams that avoid HOL blocking
Explanation: Slides 142–145: QUIC runs over UDP in the application layer; one handshake instead of two serial ones (TCP + TLS); multiple streams multiplexed without HOL blocking.


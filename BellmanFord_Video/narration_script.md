# Narration script: Bellman–Ford algorithm explained

One line per scene, in order. Time ranges are where each scene sits in the video. Record or generate the voice for each line, then lay it over the video.

1. [  0.0s –   5.0s] Bellman–Ford: how to find shortest paths even when some edges have negative weights.

2. [  4.5s –  19.7s] Some edges have negative costs, like a discount or a refund. We want the cheapest route from A to every node, even then. A greedy “closest first” rule can fail here; Bellman–Ford does not.

3. [ 19.2s –  30.4s] The idea: set the source to 0, then relax every edge again and again, V minus 1 times. One last check reveals negative cycles.

4. [ 29.9s –  40.3s] Setup: A is the source at 0, everything else is ∞. The seven edges are scanned in this fixed order, every pass.

5. [ 39.8s –  49.4s] Pass 1: scan all 7 edges in order. Edges that start at a node still at ∞ cannot help yet.

6. [ 48.9s –  55.7s] Edge A→B: 0 + 4 = 4 beats ∞, so B = 4.

7. [ 55.2s –  63.6s] Edge A→C: 0 + 5 = 5 beats ∞, so C = 5. Pass 1 is over.

8. [ 63.1s –  69.9s] Pass 2: scan every edge again, now that B and C have values.

9. [ 69.4s –  76.2s] Edge B→E: 4 + 7 = 11 beats ∞, so E = 11.

10. [ 75.7s –  82.5s] Edge B→D: 4 + 3 = 7 beats ∞, so D = 7.

11. [ 82.0s –  91.2s] Edge C→B: 5 + (−3) = 2 beats 4, so B improves to 2. The negative edge pays off.

12. [ 90.7s –  97.5s] Pass 3: B is now 2, so improvements can travel one edge further.

13. [ 97.0s – 103.8s] Edge D→E: 7 + (−2) = 5 beats 11, so E = 5.

14. [103.3s – 110.1s] Edge B→D: 2 + 3 = 5 beats 7, so D = 5.

15. [109.6s – 119.2s] Pass 4, the last of V − 1 = 4 passes. D changed last time, so E may still improve.

16. [118.7s – 125.5s] Edge D→E: 5 + (−2) = 3 beats 5, so E = 3.

17. [125.0s – 134.6s] One extra pass: no edge can improve any distance, so there is no negative cycle and these answers are final.

18. [134.1s – 145.3s] Final distances from A: B is 2, C is 5, D is 5 and E is 3. The Previous column remembers the best route.

19. [144.8s – 159.2s] Follow Previous backwards from E: D, B, C, A. The best route is A → C → B → D → E, costing 5 − 3 + 3 − 2 = 3.

20. [158.7s – 167.1s] A negative cycle breaks shortest paths, because looping around it keeps lowering the cost. Bellman–Ford detects it.

21. [166.6s – 174.2s] Compared with Dijkstra, Bellman–Ford is slower, but it allows negative weights and detects negative cycles.

22. [173.7s – 183.3s] In code it is two loops: V minus 1 passes over all edges, then one check pass for negative cycles.

23. [182.8s – 190.3s] To recap: start with the source at zero and everything else at infinity. Relax every edge, and repeat for V minus 1 passes. Do one more pass: any improvement means a negative cycle. Then follow the previous column backwards to rebuild each shortest path.

# Narration script: Dijkstra’s Algorithm explained

One line per scene, in order. Durations are the scene lengths in the video (seconds). Record or generate the voice for each line, then lay it over the video.

1. [  0.0s –   5.0s] Dijkstra’s algorithm: how to find the shortest path in a weighted graph, step by step.

2. [  4.5s –  15.7s] Imagine a map where every road has a cost: distance, time or price. We want the cheapest route from A to every other place.

3. [ 15.2s –  25.2s] The idea is simple: start at the source, always visit the closest unvisited node, and use it to improve its neighbors.

4. [ 24.7s –  35.1s] Setup: A is our source, so its distance is 0. Every other node is ∞ for now, and nothing is visited yet.

5. [ 34.6s –  40.6s] Pick the unvisited node with the smallest distance: A, at 0.

6. [ 40.1s –  48.9s] Check edge A–B: 0 + 7 = 7. That beats ∞, so B = 7, reached via A.

7. [ 48.4s –  54.8s] Check edge A–C: 0 + 9 = 9. Update C = 9.

8. [ 54.3s –  60.7s] Check edge A–F: 0 + 14 = 14. Update F = 14.

9. [ 60.2s –  68.6s] Next closest unvisited node: B, at 7. Its neighbor A is already visited, so we skip it.

10. [ 68.1s –  77.7s] From B, check B–C: 7 + 10 = 17. That is worse than C’s current 9, so we keep 9.

11. [ 77.2s –  85.2s] Check B–D: 7 + 15 = 22. D was ∞, so D = 22 for now.

12. [ 84.7s –  92.3s] Next: C, at 9. A and B are visited, so only D and F matter.

13. [ 91.8s – 101.8s] From C, check C–D: 9 + 11 = 20. That is better than 22, so D = 20, now via C.

14. [101.3s – 109.7s] Check C–F: 9 + 2 = 11. Better than 14, so F = 11, now via C.

15. [109.2s – 115.6s] Next: F, at 11. Only E is still unvisited next to it.

16. [115.1s – 123.9s] From F, check F–E: 11 + 9 = 20. E was ∞, so E = 20, via F.

17. [123.4s – 129.0s] D and E are tied at 20. We take D.

18. [128.5s – 136.5s] From D, check D–E: 20 + 6 = 26. Worse than E’s 20, so no change.

19. [136.0s – 141.6s] Last node: E, at 20. Nothing is left to improve.

20. [141.1s – 151.9s] All nodes are visited. Shortest distances from A: B is 7, C is 9, F is 11, and D and E are 20.

21. [151.4s – 168.6s] To read a route, follow the Previous column backwards: E, F, C, A. So the best path to E is A → C → F → E, with cost 20, cheaper than A → F → E at 23.

22. [168.1s – 178.1s] In code it is a short loop: take the closest node, then relax its edges. A priority queue makes it fast.

23. [177.6s – 183.6s] Dijkstra powers maps and routing, but it needs non-negative edge weights.

24. [183.1s – 190.1s] To recap: start with the source at zero and everything else at infinity. Pick the closest unvisited node. Relax its edges, updating neighbors when the new route is cheaper. Repeat until every node is visited, then follow the previous column to read any path.

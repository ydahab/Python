# Information Retrieval: 100 Multiple-Choice Questions
## Visualization and User Interface in Information Retrieval Systems

Questions per level: Understand (level 2) 25 · Apply (level 3) 25 · Analyze (level 4) 25 · Evaluate (level 5) 25 · Total 100

1. [Bloom’s level: Understand]
What is the core claim of the lecture about the relationship between the interface and the search system?
A. The interface is part of the system itself, not a layer on top of it
B. The interface is a cosmetic layer added after the ranking algorithm is finished
C. The interface matters only for mobile devices and voice assistants
D. The interface can be designed separately because users judge only ranking quality
Answer: A
Explanation: Slide 3: “The interface is the system — not a layer on top of it.” Everything the searcher experiences passes through the interface.

2. [Bloom’s level: Evaluate]
A vendor says that a large gain in mean average precision guarantees that users will finish tasks faster. Judge this claim.
A. Not supported: large differences in MAP did not make users finish simple search tasks faster
B. Supported: a large MAP gain always makes users finish tasks quickly
C. Supported: MAP differences directly measure how fast users complete tasks
D. Not supported: large MAP gains always make users complete tasks more slowly
Answer: A
Explanation: Slide 3: large differences in mean average precision did not make users finish simple tasks faster (Turpin & Scholer, 2006; Hersh et al., 2000).

3. [Bloom’s level: Understand]
Which description matches the query-response view of search?
A. Query in, ranked list out, with the query arriving fully formed
B. Search inside a larger goal, with a vague need that changes as users read
C. Search judged by the outcome of the larger task over several sessions
D. Search that needs overview, history, comparison and saving tools
Answer: A
Explanation: Slide 4: the query-response view is “query in, ranked list out”, the query arrives fully formed, it optimizes the first page and is evaluated offline, Cranfield-style.

4. [Bloom’s level: Understand]
According to the information-seeking view, how is the success of a search judged?
A. By the precision of the first page of results
B. By the outcome of the larger task the user is performing
C. By how quickly the query was typed
D. By how many results the system returns
Answer: B
Explanation: Slide 4: in the information-seeking view the search sits inside a larger goal and success is the outcome of that larger task.

5. [Bloom’s level: Analyze]
Which pairing correctly separates the two views of search?
A. Query-response: needs overview, history and saving; information-seeking: optimizes the first page
B. Query-response: the need changes as users read; information-seeking: the query arrives fully formed
C. Query-response: evaluated offline, Cranfield-style; information-seeking: evaluated with users over sessions
D. Query-response: success is the outcome of a larger task; information-seeking: success is the first page
Answer: C
Explanation: Slide 4 lists the properties of each view side by side.

6. [Bloom’s level: Evaluate]
A team evaluates an exploratory interface only with Cranfield-style offline tests. How adequate is this?
A. Adequate: offline tests are designed for exploratory tasks with changing needs
B. Inadequate: the information-seeking view is evaluated with users over sessions
C. Adequate: offline tests capture a vague need that changes as users read
D. Inadequate: only quick lookups can ever be evaluated with any method at all
Answer: B
Explanation: Slide 4: the query-response view is evaluated offline, Cranfield-style; the information-seeking view is evaluated with users, over sessions.

7. [Bloom’s level: Understand]
What is the first historical trend described in the “sixty years of search interfaces” slide?
A. The page moved from a homogeneous list to a composed page, then to a synthesized answer
B. Voice assistants replaced the single search box with one single spoken answer for the user
C. Command-line Boolean systems were replaced by CD-ROM databases that gave ranked results
D. Query formulation moved from trained intermediaries to end users; interfaces compensated with ranking, spelling correction and suggestions
Answer: D
Explanation: Slide 5, Trend 1. Trend 2 is the move from a list to a composed page and then to a synthesized answer.

8. [Bloom’s level: Understand]
What does the second historical trend say about moving from a list to a synthesized answer?
A. Lookups become slower, but more evidence is visible
B. Lookups and visible evidence both increase
C. Lookups become faster, but less evidence is visible
D. Lookups are unchanged, but trained intermediaries return
Answer: C
Explanation: Slide 5, Trend 2: the page moved from a homogeneous list to a composed page, and now to a synthesized answer: faster lookups, but less visible evidence.

9. [Bloom’s level: Analyze]
Which historical shift does the slide describe as trading faster lookups for less visible evidence?
A. The move from a composed page to a synthesized answer
B. The move from command-line Boolean to forms and first visuals
C. The move from CD-ROM databases to AltaVista and Google
D. The move from trained intermediaries to end users
Answer: A
Explanation: Slide 5, Trend 2. Trend 1 is the move of query formulation from intermediaries to end users.

10. [Bloom’s level: Evaluate]
A designer argues that replacing the list with a synthesized answer is purely an improvement. Which judgment is best supported?
A. Incomplete: answers speed up lookups, but they also make evidence less visible
B. Correct: synthesized answers show more of the evidence than a list of results does
C. Correct: lookups become slower, but the answers become safer for every kind of user
D. Irrelevant: the trend away from the list has no effect on the design of the interface
Answer: A
Explanation: Slide 5, Trend 2: faster lookups, but less visible evidence; slide 13 adds that sources and alternative views can disappear.

11. [Bloom’s level: Understand]
In MedQuery’s list of requirements, what does “Evidence at a glance” mean?
A. Quality and recency of the evidence are made visible
B. Each result explains why it is ranked in its position
C. Results are filtered by study type, publication date and journal
D. Users can answer drug-interaction questions in one click
Answer: A
Explanation: Slide 6: “Evidence at a glance — quality and recency made visible”; “Faceted filtering” covers study type, date and journal; “Explainable ranking” asks why a result is ranked there.

12. [Bloom’s level: Apply]
A MedQuery physician asks, “Does drug A interact with drug B?” Which design priority best fits this task?
A. Speed, precision at rank one and a direct answer
B. Overview, recall and serendipity across sessions
C. A visible history of reformulated queries
D. A map of the whole collection
Answer: A
Explanation: Slides 6 and 12: this is quick lookup, which rewards speed, precision at rank one and direct answers.

13. [Bloom’s level: Understand]
What is the core claim of Belkin’s ASK model, and what interface implication does the slide give?
A. Exploration brings doubt and anxiety, so the interface should provide overviews while users explore
B. Queries evolve and value accumulates, so the interface should keep a visible history of the search
C. Users cannot fully state what they lack, so the interface should help them articulate it with suggestions and examples
D. Users follow scent and build representations, so the interface should give honest cues to follow
Answer: C
Explanation: Slide 8: ASK — users cannot fully state what they lack → help articulate: suggestions, examples, feedback.

14. [Bloom’s level: Apply]
MedQuery adds citation links, source facets, alerts and export. Which model’s behaviours do these features support?
A. Belkin: articulating a vague need
B. Ellis: chaining, differentiating and monitoring
C. Bates: keeping a visible history
D. Kuhlthau: the emotional low point of exploration
Answer: B
Explanation: Slide 8: Ellis (chaining, differentiating, monitoring) → citation links, source facets, alerts, export.

15. [Bloom’s level: Apply]
A designer wants to reflect Bates’s berrypicking claim that queries evolve and value accumulates. Which feature follows from the slide?
A. A single large search box with no history
B. Only the top ten results of the latest query
C. Visible search history and persistent collections
D. Warning messages about the user’s anxiety
Answer: C
Explanation: Slide 8: Berrypicking — queries evolve; value accumulates → visible history; persistent collections.

16. [Bloom’s level: Analyze]
A clinician has only ten minutes before an appointment, and the work role constrains the search. Which model of information behaviour best explains this?
A. Belkin’s ASK model, where users cannot fully state what they lack in a query
B. Ellis’s behavioural model, with its chaining, differentiating and monitoring
C. Kuhlthau’s model, with its stages of exploration, doubt and later collection
D. Wilson’s contextual model, where search sits inside work and its limits
Answer: D
Explanation: Slide 8: Contextual — Wilson: search sits inside work and its limits → design for time pressure, roles and barriers.

17. [Bloom’s level: Analyze]
Which pair of models and design responses is matched correctly?
A. Belkin: visible history and collections; Bates: suggestions, examples and feedback
B. Kuhlthau: alerts and export of results; Ellis: overviews while the user is exploring
C. Pirolli & Card: time pressure and roles; Wilson: honest scent cues and evidence workspaces
D. Belkin: suggestions, examples and feedback; Bates: visible history, persistent collections
Answer: D
Explanation: Slide 8 gives the interface implication of each model.

18. [Bloom’s level: Evaluate]
A team proposes only a plain ranked list because queries fully describe user needs. Judge this proposal using the models of information behaviour.
A. Strong: the ASK model says that a query is a complete statement of the information need
B. Strong: Bates says that queries never change as the user reads and learns more things
C. Weak: because users never need any help with suggestions, examples or other feedback
D. Weak: ASK says users cannot fully state what they lack, so the interface should help
Answer: D
Explanation: Slide 8: ASK — users cannot fully state what they lack → help articulate with suggestions, examples and feedback; slide 4 says the need is vague and changes.

19. [Bloom’s level: Understand]
At which stage of Kuhlthau’s Information Search Process does confidence reach its lowest point?
A. Initiation
B. Collection
C. Exploration
D. Presentation
Answer: C
Explanation: Slide 9: exploration is the emotional low point of a search, marked by confusion, frustration and doubt.

20. [Bloom’s level: Apply]
Where in Kuhlthau’s process should MedQuery add facets, clusters and overviews, and where should it add saving, annotating and exporting?
A. Saving tools during exploration; structure for the presentation stage
B. Structure during initiation; saving tools during selection
C. Both only at the presentation stage
D. Structure during exploration; saving tools for the collection stage
Answer: D
Explanation: Slide 9: show structure while users explore; support collecting later with saving, annotating and exporting.

21. [Bloom’s level: Analyze]
Why do facets, clusters and overviews help most during the exploration stage?
A. Confidence is highest there, so users can already handle a complex structure of results
B. Users are ready to save and export results at that stage, so the saving tools help most
C. Users already know exactly what they need at that stage, so a list of results is enough
D. Confusion is highest there; structure turns conflicting material into a map, not noise
Answer: D
Explanation: Slide 9: show structure while users explore; facets, clusters and overviews make conflicting material look like a map, not noise.

22. [Bloom’s level: Evaluate]
A team shows nothing but a flat list during exploration and adds structure only at the end. Evaluate this plan using Kuhlthau’s curve.
A. Good: exploration is the stage at which users feel the most confident about the topic
B. Poor: confidence is lowest in exploration, when structure helps most
C. Good: structure is needed only when the findings are shown in the presentation stage
D. Poor: because confidence is at its highest during exploration, so nothing is needed then
Answer: B
Explanation: Slide 9: exploration is the emotional low point; show structure then, and support collecting later.

23. [Bloom’s level: Understand]
What is “information scent”?
A. Titles, snippets and labels that signal where value lies
B. The number of documents that a patch contains
C. The amount of effort a user is willing to spend on a task
D. The set of sources placed in the shoebox
Answer: A
Explanation: Slide 10: information scent is made of titles, snippets and labels that signal where value lies; weak scent wastes clicks and misleading scent creates false trails.

24. [Bloom’s level: Understand]
In the foraging and sensemaking diagram, which part of the process do most search interfaces serve?
A. The schema and hypotheses stage of the sensemaking loop
B. The foraging loop, up to the evidence file
C. The presentation stage at the end of the sensemaking loop
D. The whole sensemaking loop equally
Answer: B
Explanation: Slide 10: search tools serve only the first third of sensemaking; the highlighted boxes mark where most search interfaces stop.

25. [Bloom’s level: Apply]
A result link is labelled “Full text” but opens a page with only an abstract. Which concept does this illustrate?
A. Weak information scent that wastes no clicks
B. Position bias
C. Banner blindness
D. Misleading information scent, which creates false trails
Answer: D
Explanation: Slide 10: weak scent wastes clicks; misleading scent creates false trails.

26. [Bloom’s level: Analyze]
How do weak scent and misleading scent differ?
A. Weak scent creates false trails; misleading scent wastes clicks
B. Weak scent wastes clicks; misleading scent creates false trails
C. Weak scent helps users leave a patch; misleading scent keeps them in it
D. They are the same thing with different names
Answer: B
Explanation: Slide 10: weak scent wastes clicks; misleading scent creates false trails.

27. [Bloom’s level: Analyze]
Which stages of the sensemaking loop are not served by most search interfaces?
A. Sources, shoebox and evidence file
B. Schema, hypotheses and presentation
C. Only the evidence file
D. Only the sources
Answer: B
Explanation: Slide 10: the highlighted foraging boxes are where most interfaces stop; schema, hypotheses and presentation belong to the sensemaking loop.

28. [Bloom’s level: Evaluate]
A team claims that an interface that only retrieves sources already supports analysts completely. Judge this claim.
A. Not supported: search tools serve only the first third of sensemaking
B. Supported: foraging is the whole of sensemaking
C. Supported: schema and hypotheses are handled by search boxes
D. Not supported: because analysts do not use sources
Answer: A
Explanation: Slide 10: search tools serve only the first third of sensemaking; schema, hypotheses and presentation are beyond where most interfaces stop.

29. [Bloom’s level: Understand]
According to the slide on Marchionini’s search activities, what does exploratory search reward?
A. Speed, precision at rank one, and direct answers for a single, well-defined question
B. Short queries, known items, navigation and answers that come back in a single step
C. Fast first clicks and a low reformulation rate on each of the queries in the session
D. Overview, recall, serendipity, and comparing and saving across sessions
Answer: D
Explanation: Slide 12: lookup rewards speed, precision at rank one and direct answers; exploration rewards overview, recall, serendipity and comparing and saving across sessions.

30. [Bloom’s level: Apply]
A clinician wants to compare studies and analyse and discover patterns about a rare vasculitis. Which Marchionini activities are involved?
A. Lookup only
B. Lookup and navigation
C. Learn and investigate, which together make up exploratory search
D. Learn only, because investigating is not part of search
Answer: C
Explanation: Slide 12: learn (compare, understand) and investigate (analyse, discover) together form exploratory search.

31. [Bloom’s level: Analyze]
An engine is tuned only for lookup, and explorers use it. What follows according to the slide?
A. Explorers find answers faster, and logs show higher precision
B. Explorers abandon sources, and logs show better recall
C. Explorers reformulate repeatedly, and logs misread this as ranking failure
D. Explorers use more facets, and logs show greater serendipity
Answer: C
Explanation: Slide 12: tuned only for lookup, an engine pushes explorers into repeated reformulation — which logs misread as ranking failure.

32. [Bloom’s level: Evaluate]
A product manager says that frequent reformulation proves that the ranking is failing. Judge this claim.
A. Correct: reformulation always signals failure
B. Correct: only lookups need reformulation
C. Not necessarily: reformulation is normal when users are exploring
D. Not necessarily: because reformulation never happens in exploration
Answer: C
Explanation: Slides 12 and 24: tuned only for lookup an engine pushes explorers into reformulation that logs misread; reformulation rate is normal when exploring.

33. [Bloom’s level: Understand]
Which point belongs to the optimistic case for chat as the interface?
A. Clarifying questions and mixed initiative make complex, vague needs easier to express
B. About half of generated sentences are fully supported by their citations
C. Sources and alternative views disappear
D. A linear chat is poor at showing a space of options
Answer: A
Explanation: Slide 13: the optimistic case lists easier expression of complex needs, clarifying questions and mixed initiative, and synthesis that saves opening many documents. The other three are in the skeptical case.

34. [Bloom’s level: Analyze]
Which statement is part of the skeptical case about chat as the interface?
A. Clarifying questions and mixed initiative
B. Synthesis saves opening many documents
C. Complex, vague needs are easier to express
D. Sources and alternative views disappear
Answer: D
Explanation: Slide 13: the skeptical case includes disappearing sources and alternatives, about half of generated sentences fully supported by citations, and a linear medium that is poor at showing options.

35. [Bloom’s level: Analyze]
Under the “likely outcome” of a division of labour, which task is best assigned to lists, facets and visuals rather than to conversation?
A. Articulation of a vague need
B. Synthesis across many documents
C. Overview, comparison and verification
D. Clarifying questions
Answer: C
Explanation: Slide 13: conversation for articulation and synthesis; lists, facets and visuals for overview, comparison and verification.

36. [Bloom’s level: Evaluate]
A team proposes that a chat assistant should fully replace the list in MedQuery. Which judgment fits the slides?
A. Risky: sources can disappear and citations often fail to support claims; a division of labour is likelier
B. Safe: a chat assistant always shows its sources and the alternative views to the user
C. Safe: a chat is good at showing a whole space of options at the same time to the user
D. Risky only because a chat is always too slow to be used by clinicians for their searches
Answer: A
Explanation: Slides 13 and 26: the skeptical case and chat-assistant failures; the likely outcome is conversation for articulation and synthesis, and lists, facets and visuals for overview, comparison and verification.

37. [Bloom’s level: Understand]
According to the accuracy ranking of visual channels, which channel is the most accurate?
A. Length
B. Area
C. Position on a common scale
D. Colour saturation and shading
Answer: C
Explanation: Slide 15: after Cleveland & McGill, position on a common scale is first (most accurate) and colour saturation and shading is last.

38. [Bloom’s level: Understand]
Which encoding does the slide recommend for a nominal variable such as document type?
A. Position on a common scale
B. Ordered lightness
C. Length
D. Hue plus shape
Answer: D
Explanation: Slide 15: for document type (nominal) the good channel is hue plus shape; evidence level (ordinal) uses position or ordered lightness.

39. [Bloom’s level: Apply]
MedQuery wants to show a relevance score so that users can judge it accurately. Which encoding should it use?
A. Colour intensity that gets darker as the score goes higher
B. A bar whose length shows the score
C. Angle between two lines drawn from one centre point
D. Volume of a three-dimensional shape for each of the results
Answer: B
Explanation: Slide 15: a score shown as a bar is judged far more accurately than the same score shown as colour intensity.

40. [Bloom’s level: Apply]
Which channel does the slide give for showing publication year?
A. Position on a time axis
B. Hue plus shape, with a different symbol for each year
C. Area of a circle that grows with the year of publication
D. Colour saturation that fades for older articles in the list
Answer: A
Explanation: Slide 15 mapping table: publication year → position on a time axis.

41. [Bloom’s level: Apply]
MedQuery must show the “evidence level” of each result, an ordinal variable. Which channels are listed as good?
A. Hue plus shape, as for the nominal document types
B. Position or ordered lightness
C. Proximity and links drawn between the similar documents
D. Area and volume of the symbols that stand for each level
Answer: B
Explanation: Slide 15: evidence level (ordinal) → position, ordered lightness.

42. [Bloom’s level: Analyze]
Why is a score shown as a bar judged more accurately than the same score shown as colour intensity?
A. Length is higher than colour saturation in the accuracy ranking of visual channels
B. Colour saturation is higher than length in the accuracy ranking
C. Bars use position on non-aligned scales, which is the least accurate
D. Colour intensity is judged as an angle
Answer: A
Explanation: Slide 15: length ranks third; colour saturation and shading ranks last.

43. [Bloom’s level: Analyze]
Which list orders channels from most to least accurate?
A. Length, position on a common scale, colour saturation and shading, area
B. Area, length, position on a common scale, colour saturation and shading
C. Position on a common scale, length, area, colour saturation and shading
D. Colour saturation and shading, area, length, position on a common scale
Answer: C
Explanation: Slide 15: 1 position on a common scale, 3 length, 5 area, 7 colour saturation and shading.

44. [Bloom’s level: Evaluate]
A team encodes the ordinal variable “evidence level” with hue alone. Evaluate the choice.
A. Good: hue is the most accurate channel that the slide lists for ordinal data
B. Good: hue alone is the channel that the slide lists for the evidence level
C. Poor: position or ordered lightness fit ordinal data; hue plus shape fits nominal data
D. Poor: because evidence level should be shown only with the volume of a shape
Answer: C
Explanation: Slide 15 mapping table: evidence level (ordinal) → position, ordered lightness; document type (nominal) → hue plus shape.

45. [Bloom’s level: Evaluate]
A designer plans to encode a precise quantity with the area of circles. Evaluate this plan using the accuracy ranking.
A. Strong: area is the most accurate channel in the accuracy ranking of the channels
B. Weak: area ranks below position and length, which judge quantities better
C. Strong: area ranks above length in the ranking after Cleveland and McGill (1984)
D. Weak: area is more accurate than position, but it takes longer to draw on the screen
Answer: B
Explanation: Slide 15: area is fifth, below position (1, 2) and length (3); the LDAvis case (slide 26) also warns about area encoding.

46. [Bloom’s level: Understand]
In the mapping of Shneiderman’s mantra to search, which items correspond to “details on demand”?
A. Facet counts, clusters and a year histogram
B. Facets, query refinement and brushing
C. A preview pane, tooltips and the document itself
D. Position, length and one pop-out cue
Answer: C
Explanation: Slide 16: overview = facet counts, clusters, year histogram; zoom and filter = facets, refinement, brushing; details on demand = preview pane, tooltips, the document.

47. [Bloom’s level: Understand]
In Munzner’s nested model, which threat is attached to the “domain situation” level?
A. Solving the wrong problem
B. Showing the wrong thing
C. A design that does not communicate
D. An algorithm that is too slow
Answer: A
Explanation: Slide 16: domain situation → wrong problem; data/task abstraction → wrong thing shown; encoding/interaction → does not communicate; algorithm → too slow.

48. [Bloom’s level: Apply]
In MedQuery, the facet counts and the year histogram support which step of Shneiderman’s mantra?
A. Overview first
B. Zoom and filter
C. Details on demand
D. Brushing
Answer: A
Explanation: Slide 16: overview = facet counts, clusters, a year histogram.

49. [Bloom’s level: Apply]
A team builds a polished, fast result visualization, but clinicians never needed the question it answers. Which level of Munzner’s model failed?
A. The algorithm, where the threat is being too slow
B. The encoding, where the threat is a design that does not communicate
C. Details on demand, which is not a level of the model
D. The domain situation, where the threat is the wrong problem
Answer: D
Explanation: Slide 16: many failed visualizations were well built at the inner levels but answered a question users did not have, which is the domain-situation threat.

50. [Bloom’s level: Analyze]
How do Shneiderman’s mantra and Munzner’s nested model differ in purpose?
A. The mantra lists threats at four levels; the nested model orders the three steps of what users see
B. Both only describe the speed of the algorithms, one for result lists and one for facets
C. Both only describe the choice of colours, one for the overview and one for the details
D. The mantra says what users see (overview, zoom and filter, details); the nested model says what can go wrong at each level
Answer: D
Explanation: Slide 16: the mantra has three steps for what users see; the nested model has four levels, each with a threat.

51. [Bloom’s level: Analyze]
In Munzner’s nested model, which pairing of level and threat is correct?
A. Data/task abstraction: too slow; algorithm: wrong thing shown
B. Encoding/interaction: wrong problem; domain situation: does not communicate
C. Data/task abstraction: wrong thing shown; algorithm: too slow
D. Algorithm: does not communicate; encoding/interaction: too slow
Answer: C
Explanation: Slide 16: domain situation → wrong problem; data/task abstraction → wrong thing shown; encoding/interaction → does not communicate; algorithm → too slow.

52. [Bloom’s level: Evaluate]
A team spends months making a visualization algorithm fast, but it shows data the users never asked about. Judge the effort using Munzner’s model.
A. Well placed: algorithm speed solves the problems at every level of the nested model
B. Well placed: the algorithm is the only level of the model whose threat really matters
C. Misplaced: the failure is at an outer level, which a fast algorithm cannot fix
D. Misplaced: because algorithms are not part of the nested model of visualization design
Answer: C
Explanation: Slide 16: many failed visualizations were well built at the inner levels but answered a question users did not have; the algorithm level’s threat is only “too slow”.

53. [Bloom’s level: Understand]
In the anatomy of a search result, which part is described as the strongest scent?
A. The site and URL
B. The action links such as Save and Cite
C. The title
D. The evidence badge
Answer: C
Explanation: Slide 18: “The title is the strongest scent”; a query-biased snippet with highlighted terms shows why it matched.

54. [Bloom’s level: Apply]
A snippet shows the sentence in which the query terms occur, with the terms highlighted. What does the slide say this does?
A. It identifies the source and trust of the site
B. It shows why the result matched
C. It adds action links for collecting
D. It labels the evidence level
Answer: B
Explanation: Slide 18: a query-biased snippet with highlighted terms shows why it matched (relevance evidence).

55. [Bloom’s level: Analyze]
In the anatomy of a result, how are the five parts grouped?
A. Identity (1–2); relevance evidence (3); context and action (4–5)
B. Identity (1); relevance evidence (2–3); context and action (4–5)
C. Relevance evidence (1); identity (2–3); context and action (4–5)
D. Context and action (1–3); relevance evidence (4); identity (5)
Answer: B
Explanation: Slide 18: 1 identity; 2–3 relevance evidence (title, snippet); 4–5 context and action (metadata, evidence badges, actions).

56. [Bloom’s level: Evaluate]
A designer replaces query-biased snippets with a fixed opening sentence for every result. Judge this change using slide 18.
A. Better: a fixed first sentence shows why a result matched the query terms that were typed
B. Better: highlighting the query terms hides the relevance evidence that users need to see
C. Neutral: the snippet has no effect on how users judge the relevance of each of the results
D. Likely worse: highlighted, query-biased snippets show why a result matched
Answer: D
Explanation: Slide 18: a query-biased snippet with highlighted terms shows why it matched; notes cite Tombros & Sanderson (1998) on faster, more accurate relevance judgments.

57. [Bloom’s level: Understand]
What does position bias mean in the eye-tracking findings?
A. Users ignore regions that look like ads
B. Fixations cluster in a top-left triangle on ten-link pages
C. Users read two horizontal sweeps and then scan down the left edge
D. Users favoured the top result even when results 1 and 2 were swapped
Answer: D
Explanation: Slide 19: position bias (Joachims et al., 2005); golden triangle, F-pattern and banner blindness are the other three findings.

58. [Bloom’s level: Apply]
A designer places the best answer in a box that looks like an advertisement. Which finding predicts the outcome?
A. Position bias, because the box is placed at the top of the page, above the first result
B. The golden triangle, because the box is placed at the left of the top of the page
C. Banner blindness: ad-like regions are ignored even when they hold the answer
D. The F-pattern, because a wide box attracts two horizontal sweeps near the top of the page
Answer: C
Explanation: Slide 19: regions that look like ads are ignored, even when they hold the answer (Benway & Lane, 1998).

59. [Bloom’s level: Apply]
In an experiment the first two results are swapped, and users still click the top one more. Which finding does this repeat?
A. Banner blindness
B. Position bias
C. The golden triangle
D. The F-pattern
Answer: B
Explanation: Slide 19: “Users favoured the top result even when results 1 and 2 were swapped” (Joachims et al., 2005).

60. [Bloom’s level: Analyze]
Which description matches the F-pattern rather than the golden triangle?
A. Fixations cluster at the top left of ten-link pages
B. Users favour the top result even when swapped
C. Users ignore regions that look like ads
D. Two horizontal sweeps near the top, then a scan down the left edge
Answer: D
Explanation: Slide 19: F-pattern (Nielsen, 2006); the golden triangle is a cluster of fixations at the top left on ten-link pages.

61. [Bloom’s level: Analyze]
Why should clicks not be treated as a pure measure of relevance?
A. Clicks are always random, so that they carry no information about the results at all
B. Visually rich elements redistribute attention, so clicks reflect presentation as well as relevance
C. Users never click on the top result, so the clicks cannot be used as a measure of relevance
D. Clicks measure only the speed of the algorithm and not what the users see on the screen
Answer: B
Explanation: Slide 19 (notes): clicks mix relevance with presentation effects; visually rich elements redistribute attention, so they act as ranking decisions.

62. [Bloom’s level: Evaluate]
A team styles an important answer box like an advertisement. Evaluate the decision.
A. Good: ad-like regions attract the greatest share of attention from the users of the page
B. Good: users read the ads first, because they sit in the golden triangle of the page
C. Poor: ad-like regions are ignored even when they hold the answer
D. Neutral: users treat every region of the results page in exactly the same way as any other
Answer: C
Explanation: Slide 19: banner blindness — regions that look like ads are ignored, even when they hold the answer.

63. [Bloom’s level: Evaluate]
A colleague says that visual decoration of results does not change ranking, because only the ranking algorithm decides. Judge this claim.
A. Supported: only the ranking algorithm decides what users look at on the page of results
B. Not supported: visually rich elements redistribute attention, so they act as ranking decisions
C. Supported: eye-tracking found that the layout of the page has no effect on attention at all
D. Not supported: because eye-tracking studies show that users ignore the top result of the list
Answer: B
Explanation: Slide 19 (notes): visually rich elements redistribute attention, so they are in effect ranking decisions the ranking system did not take.

64. [Bloom’s level: Understand]
What is the purpose of a query preview?
A. To show counts before users commit, which prevents dead ends
B. To rewrite the query with synonyms without telling the user
C. To display the full text of the top result
D. To rank facets by publication year
Answer: A
Explanation: Slide 20: “Counts before users commit prevent dead ends” (Doan, Plaisant & Shneiderman, 1996).

65. [Bloom’s level: Apply]
MedQuery rewrites “heart attack” into the chip “Myocardial Infarction (MeSH) ×”. A user does not want the expansion. Which feature lets the user act?
A. A hidden setting in the account page
B. The editable chip with the × to remove it
C. A longer snippet
D. A tag cloud of expansions
Answer: B
Explanation: Slide 20: the query is shown as “Interpreted as” chips with × so users can remove an interpretation.

66. [Bloom’s level: Apply]
A query returns no results, and the interface says, “No results for X; showing results without Y.” Which principle is applied?
A. Query preview, which shows the result counts before the user commits to the query
B. Honest relaxation, keeping users in control
C. Position bias, which makes the user prefer the first result even when it is swapped
D. Information scent, which signals where the value lies through titles and snippets
Answer: B
Explanation: Slide 20: honest relaxation — “No results for X; showing results without Y” keeps users in control.

67. [Bloom’s level: Analyze]
How do query previews differ from honest relaxation?
A. Previews tell users what was dropped from the query; honest relaxation shows counts before they commit
B. Previews rewrite the query silently with synonyms; honest relaxation hides the counts of the results
C. Previews show counts before users commit; honest relaxation says what was dropped when there are no results
D. Both are the same technique, which is given two different names in the slides by the authors
Answer: C
Explanation: Slide 20: query previews (counts before users commit) versus honest relaxation (“No results for X; showing results without Y”).

68. [Bloom’s level: Evaluate]
A team silently rewrites queries with MeSH terms and expansions. Evaluate against slide 20.
A. Strong: users should never be shown how the system has interpreted the query that they typed
B. Strong: the expansions and the mappings to MeSH terms should always be hidden from the users
C. Weak: users should see how the system read the query, with editable chips
D. Weak: because query rewriting is never helpful in a medical collection of the kind MedQuery has
Answer: C
Explanation: Slide 20: show users how the system read their query (“Interpreted as” chips with ×).

69. [Bloom’s level: Understand]
Why does the faceted navigation slide advise showing counts next to facet values?
A. They replace the need for the ranked list
B. They preview results and summarize the set
C. They allow every facet to be shown at once
D. They sort evidence levels by frequency
Answer: B
Explanation: Slide 21: DO “show counts: they preview results and summarize the set”; DON’T show every facet at once or sort evidence levels by count.

70. [Bloom’s level: Apply]
How should MedQuery order the study-type facet (meta-analysis, systematic review, RCT, cohort, case report)?
A. By count, with the largest group first
B. Alphabetically
C. In random order so that no study type is favoured
D. In evidence order, because it is an ordinal facet
Answer: D
Explanation: Slide 21: keep ordinal facets in their natural order; don’t sort evidence levels by count.

71. [Bloom’s level: Apply]
MedQuery offers a publication-year range slider. Which addition does the slide recommend?
A. A tag cloud beside the slider
B. A second slider for journal names
C. A histogram behind the range slider
D. A pop-up that hides the counts
Answer: C
Explanation: Slide 21: DO put a histogram behind range sliders.

72. [Bloom’s level: Apply]
Recent articles are not yet indexed, so filters by study type silently drop them. What should the interface do?
A. Hide the facet until all articles are indexed
B. Sort the facet values by count
C. Show every facet at once
D. Disclose the metadata gaps that hide documents
Answer: D
Explanation: Slides 21 and 26: disclose metadata gaps (PubMed lesson: filters miss not-yet-indexed papers).

73. [Bloom’s level: Analyze]
Why does the slide say to keep ordinal facets in their natural order instead of sorting by count?
A. Counts are never accurate enough, so they cannot be used to order the values of a facet
B. An ordinal facet’s order, such as evidence level, carries meaning that a count sort would destroy
C. Sorting by count makes the list of facet values longer than the natural order of the values
D. The natural order shortens the vocabulary of the index that is used to build the facets
Answer: B
Explanation: Slide 21: DO keep ordinal facets in their natural order; DON’T sort evidence levels by count (study type is shown in evidence order).

74. [Bloom’s level: Evaluate]
A team wants to use a tag cloud as the main way to navigate journals. Evaluate this choice.
A. Good: the slide says that tag clouds are faster than lists for navigating through journals
B. Poor: the slide says not to use a tag cloud, because lists are faster
C. Good: the slide says that tag clouds replace the need to show counts next to each of the values
D. Poor: because the slide says that a tag cloud is too long to be displayed on a results page
Answer: B
Explanation: Slide 21: DON’T navigate by tag cloud — lists are faster (Halvey & Keane, 2007).

75. [Bloom’s level: Evaluate]
A team displays every available facet at once to give users maximum choice. Evaluate this decision.
A. Good: the slide says that more facets always help users in their exploration of a topic
B. Poor: the slide advises against showing every facet at once
C. Good: the slide says that facets should never be selected by the users of the interface
D. Poor: because the slide says that facets should never have counts shown next to their values
Answer: B
Explanation: Slide 21: DON’T show every facet at once.

76. [Bloom’s level: Understand]
According to the document-map slide, when does a map help?
A. When the map is the only view of the results, and the users trust the labels of the clusters
B. When the task is exploratory, users are trained, the encoding shows structure they care about, and the map is linked to the list
C. When the projection is read as a geography, and the distances between clusters are interpreted
D. When the prominence of a cluster on the map is taken as a sign of how important the cluster is
Answer: B
Explanation: Slide 22: the “helps when” conditions are exploratory tasks, trained users, meaningful structure and a map linked to the list; the other options are in the “misleads when” column.

77. [Bloom’s level: Analyze]
On the UMAP-style document map, which reading is a misinterpretation?
A. Reading the legend that shows study types by shape
B. Using the map together with the linked result list
C. Noting that the top ten results lie in one region
D. Treating the distances between clusters as meaningful
Answer: D
Explanation: Slide 22: “distances between clusters carry no meaning”; the map misleads when projections are read as geography, cluster labels are trusted or prominence is mistaken for importance.

78. [Bloom’s level: Evaluate]
A team ships a UMAP-style document map as the only results display for untrained users doing quick lookups. Judge the decision.
A. Recommended: maps always beat good text interfaces for the users of a general search service
B. Not recommended: maps help exploratory tasks with trained users and a link to the list
C. Recommended: maps are the best design for quick lookups by users who have had no training
D. Not recommended: because maps cannot show clusters of the results to the users of the system
Answer: B
Explanation: Slide 22: a map helps when the task is exploratory, users are trained and the map is linked to the list.

79. [Bloom’s level: Understand]
What do Hersh et al. (2000) and Turpin & Scholer (2006) show about offline metrics, according to the evaluation slide?
A. Better rankings always meant faster task completion
B. Offline metrics are the only valid way to evaluate an interface
C. Better rankings did not mean better task performance
D. Task performance depends only on the interface colours
Answer: C
Explanation: Slide 24: offline metrics cannot evaluate an interface; better rankings did not mean better task performance.

80. [Bloom’s level: Apply]
MedQuery wants to compare two result-page layouts with real users at scale. Which method listed on the evaluation slide fits?
A. Diary studies
B. NASA-TLX alone
C. Think-aloud with a single participant
D. A/B testing and interleaving
Answer: D
Explanation: Slide 24: the listed methods include think-aloud, diary studies, lab experiments, A/B and interleaving, crowdsourcing, NASA-TLX and simulated work tasks; A/B and interleaving compare variants with live use.

81. [Bloom’s level: Analyze]
Why is dwell time a measure to interpret with caution?
A. It depends on length and task
B. It always means that a result is irrelevant
C. It cannot be measured
D. It measures only the colour of the page
Answer: A
Explanation: Slide 24: dwell time suggests likely relevance; the caution is that it depends on length and task.

82. [Bloom’s level: Analyze]
Which measure is closest to user value, and what is its limitation?
A. Session success, which is hard to label at scale
B. Time to first click, which is hard to measure
C. Abandonment, which is unambiguous
D. Task completion time, which is closest to learning
Answer: A
Explanation: Slide 24: session success — closest to user value; caution: hard to label at scale.

83. [Bloom’s level: Evaluate]
A team measures interface success by abandonment alone and treats it as failure. Judge the approach.
A. Sound: abandonment always means that the user failed to find what he or she was looking for
B. Sound: abandonment is unambiguous for any interface that shows direct answers to its users
C. Flawed: abandonment can be failure or a good answer, and is ambiguous with direct answers
D. Flawed: because abandonment is always a sign of a good answer and never a sign of failure
Answer: C
Explanation: Slide 24: abandonment — failure, or a good answer; caution: ambiguous with direct answers.

84. [Bloom’s level: Evaluate]
A team concludes that the interface with the shortest task time is the best for learning tasks. Judge this conclusion.
A. Unsafe: faster is not necessarily better for learning
B. Safe: faster is always better for learning
C. Safe: task time measures knowledge gained
D. Unsafe: task time cannot be measured
Answer: A
Explanation: Slide 24: task completion time suggests overall efficiency; caution: faster ≠ better for learning.

85. [Bloom’s level: Understand]
What should an explanation show first by default in the layered explanation approach?
A. A structured factor chart with the contribution of each of the factors
B. The full method documentation, written for people who want to audit it
C. A list that shows every one of the ranking features and its weight
D. One specific reason, as a label or a plain sentence
Answer: D
Explanation: Slide 25: layer 1 is one specific reason by default, layer 2 structured detail on demand (a factor chart), layer 3 method documentation for those who want to audit.

86. [Bloom’s level: Apply]
MedQuery shows “Ranked 2nd mainly because it is a 2024 meta-analysis that matches all three of your query concepts.” Which layer of explanation is this?
A. The second layer: a structured factor chart
B. The third layer: method documentation
C. The first layer: one specific, checkable reason
D. None, because it is not an explanation
Answer: C
Explanation: Slide 25: layer 1 is one specific reason by default, a label or one plain sentence; the factor chart and documentation are layers 2 and 3.

87. [Bloom’s level: Analyze]
Why does the slide call for explanations to be “checkable”?
A. Explanations can raise trust whether the AI is right or wrong
B. Explanations always lower the trust of the users in the answers that are shown
C. Users never read the explanations that the system shows next to the answer
D. Checkable explanations are always shorter than all of the other kinds of explanation
Answer: A
Explanation: Slide 25: explanations can raise trust whether the AI is right or wrong (Bansal et al., 2021), so reasons should be checkable.

88. [Bloom’s level: Evaluate]
A team shows every result with a full factor chart and method documentation by default. Evaluate this design against the layered approach.
A. Overloaded: one specific reason by default, detail on demand and documentation for auditors
B. Ideal: showing more detail by default is always better for the users of the system
C. Ideal: the third layer of documentation should be shown first to all of the users
D. Overloaded: because explanations should never be shown next to any of the results at all
Answer: A
Explanation: Slide 25: layer 1 one specific reason by default; layer 2 structured detail on demand; layer 3 method documentation for those who want to audit.

89. [Bloom’s level: Evaluate]
A designer reasons that because explanations raise trust, they are always beneficial. Judge this reasoning.
A. Complete: trust that is raised by an explanation is always justified for the user of the system
B. Incomplete: explanations can raise trust whether the AI is right or wrong, so they must be checkable
C. Complete: explanations lower the trust of the users whenever the AI turns out to be wrong
D. Incomplete: because explanations never change the trust of the users in the answers of the AI
Answer: B
Explanation: Slide 25: explanations can raise trust whether the AI is right or wrong (Bansal et al., 2021).

90. [Bloom’s level: Apply]
A collection’s search box shows nothing useful until a user types a query. Which case-study lesson applies?
A. Overview before search (Europeana)
B. Composition is ranking (Google SERP)
C. Expose the interpretive knob (LDAvis)
D. Support the whole sensemaking loop (IN-SPIRE, Jigsaw)
Answer: A
Explanation: Slide 26: Europeana’s “stingy” search box and inconsistent metadata → lesson: overview before search.

91. [Bloom’s level: Analyze]
Which system–problem pairing is correct in the case studies?
A. PubMed: filters miss not-yet-indexed papers; chat assistants: citations often do not support claims
B. PubMed: citations often do not support claims; chat assistants: filters miss papers
C. LDAvis: filters miss papers; Europeana: citations often do not support claims
D. Google SERP: map distances over-read; LDAvis: sources recede
Answer: A
Explanation: Slide 26: What failed — PubMed: filters miss not-yet-indexed papers; chat assistants: citations often do not support claims.

92. [Bloom’s level: Evaluate]
A team argues that placing a direct answer above the result list is merely a layout choice. Judge using the Google SERP case.
A. Correct: composition has no effect on ranking, so the layout is only a matter of looks and style
B. Correct: sources always become more visible when a direct answer is placed above the list
C. Mistaken: because direct answers never speed up the lookups of the users of a search engine
D. Mistaken: composition is ranking, since sources recede and answer errors look authoritative
Answer: D
Explanation: Slide 26: Google SERP — direct answers speed up lookups, but sources recede and answer errors look authoritative; lesson: composition is ranking.

93. [Bloom’s level: Evaluate]
A chat assistant cites a source after every sentence. A team treats every cited sentence as verified. Judge this assumption.
A. Safe: a citation placed after a sentence always supports the claim that is made in that sentence
B. Unsafe: citations often do not support claims, so claim-level, checkable citations are needed
C. Safe: chat assistants never make claims that would need to be checked against their sources
D. Unsafe: because citations should be removed from the answers that chat assistants generate
Answer: B
Explanation: Slide 26: chat assistants — citations often do not support claims; lesson: claim-level, checkable citations.

94. [Bloom’s level: Understand]
What does the future results page look like according to the slide on the future of the results page?
A. The list stays on top of the page, and the generated answer is hidden below the results
B. Generated answers replace the verification of sources and the comparison of results entirely
C. Generated answers come first for lookups, and the list moves underneath for verifying and exploring
D. Every page is identical for every query, with an answer, a list and a map shown together
Answer: C
Explanation: Slide 27: generated answers will increasingly come first for lookups; the list moves underneath them.

95. [Bloom’s level: Analyze]
Which two open problems determine whether answer-first interfaces are safe in high-risk fields such as medicine?
A. Provenance and support, and uncertainty
B. Accessibility, and conversation state
C. Embedding-space overviews, and generative UI
D. Evaluating new interfaces, and immersive retrieval
Answer: A
Explanation: Slide 28 (notes): provenance and support and uncertainty will decide whether answer-first interfaces are safe in high-risk domains such as medicine.

96. [Bloom’s level: Understand]
Which of the following is one of the six open problems for visualization in IR listed on the slide?
A. Replacing every ranked list with a tag cloud, so that users scan all the results at one glance
B. Returning to command-line Boolean queries, which only the experts of a field can really use
C. Removing all of the generated answers from every one of the interfaces of search systems
D. Accessibility: visual IR that works with screen readers, low vision and cognitive load
Answer: D
Explanation: Slide 28: provenance and support, uncertainty, embedding-space overviews, evaluating new interfaces, accessibility and conversation state.

97. [Bloom’s level: Evaluate]
A future “answer-first” MedQuery shows generated claims with no indication of how many studies support or contradict each. Evaluate this design.
A. Strong: claims should never show the amount of support that they have from the studies
B. Strong: conflicting evidence should be hidden from the clinicians who read the generated answers
C. Weak: because answer-first designs never use claims that are based on studies of the topic
D. Weak: the mock-up marks each claim as supported or conflicting, and provenance is an open problem
Answer: D
Explanation: Slides 28–29: the future MedQuery mock-up marks claims as “Supported: 2 RCT subgroups · 1 meta-analysis” or “Conflicting: 1 cohort study”; showing how well each claim is supported is an open challenge.

98. [Bloom’s level: Apply]
Which evaluation does the final MedQuery design use, according to the end-to-end design slide?
A. Click counts of the clinicians, taken on its own without any other measure
B. Offline mean average precision, computed on a fixed set of queries
C. Tag clouds that are built from the free comments written by the users
D. Simulated clinical tasks and NASA-TLX
Answer: D
Explanation: Slide 29: §10 — evaluate with simulated clinical tasks and NASA-TLX.

99. [Bloom’s level: Apply]
Why does MedQuery’s evidence badge use shape, a text label and ordered lightness?
A. So it does not rely on colour alone, which helps clinicians with colour-vision deficiency
B. Because area is the most accurate visual channel for showing the type of a study
C. Because hue is the best channel that the slides give for ordinal evidence levels
D. Because shapes and labels make the page load faster than a coloured badge would
Answer: A
Explanation: Slide 29 (notes): the badge encodes type with shape, text label and ordered lightness, so it does not depend on colour alone, for colour-blind clinicians; slide 15 lists ordered lightness for ordinal data.

100. [Bloom’s level: Apply]
A results page can use only one pop-out cue. Which signal do the slide notes suggest is the usual best candidate?
A. The journal’s logo placed on the right of the title of each result
B. The publication year of each result, printed in bold red letters
C. A flashing banner that says “new” on every one of the recent results
D. The match between result text and the query terms
Answer: D
Explanation: Slide 30 (notes): spend perception wisely — keep one pop-out cue for the most important signal, often the match of query terms (slide 30: “position and length for what matters; one pop-out cue”).


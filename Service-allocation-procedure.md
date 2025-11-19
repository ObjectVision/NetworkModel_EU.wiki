### Coordinated location selection

- Equitable accessibility versus cost efficiency.
- Constraints: facility size, bandwidths, maximum allowed travel time.
- Define zones in which a facility needs to be at least within x minutes, even if this is inefficient; then apply three variants:
  - Everything is in the zone (full equity variant)
  - Locations that meet a set of criteria are in the zone (restricted intervention variant)
  - Free market variant

#### Policy options

1. Guaranteed availability: each client location $i$ must have at least one available service provider $j$ with $t_{ij} \leq t_{set}$.
2. Zoned availability: availability is guaranteed only for clients within designated zones:  
   - Let $Z_i = 1$ indicate that client $i$ lies within a protected zone.  
   - For all such $i$, there must exist a provider $j$ with $t_{ij} \leq t_{zone}$.
3. No-promises rule: service providers may choose not to serve sparsely populated areas. A provider $j$ may only open if it can supply at least $Q_{opt}$ demand within acceptable travel time $t_{max}: for each $y_j = 1$ $\sum_{i} x_{ij} \ge Q_{opt}$.

Note that 1 and 3 are special cases of 2 with $t_{zone} = \inf$ or $0$, respectively.


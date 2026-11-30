# OSTEP Ch. 22


source: https://github.com/remzi-arpacidusseau/ostep-homework

## Simulation tasks (paging-policy.py):
additional scripts: local-stream process-addresses  random-stream.py  run

## 1. ./paging-policy.py -n 10
cachesize 3

### -s 0

#### --policy=FIFO


- 8 -> miss -> 8
- 7 -> miss -> 8 7
- 4 -> miss -> 8 7 4
- 2 -> miss -> 7 4 2
- 5 -> miss -> 4 2 5
- 4 -> hit  -> 4 2 5
- 7 -> miss -> 2 5 7
- 3 -> miss -> 5 7 3
- 4 -> miss -> 7 3 4
- 5 -> miss -> 3 4 5

1 hit, 9 misses


#### --policy=LRU

- 8 -> miss -> 8
- 7 -> miss -> 8 7
- 4 -> miss -> 8 7 4
- 2 -> miss -> 7 4 2
- 5 -> miss -> 4 2 5
- 4 -> hit  -> 2 5 4
- 7 -> miss -> 5 4 7
- 3 -> miss -> 4 7 3
- 4 -> hit  -> 7 3 4
- 5 -> miss -> 3 4 5

2 hits, 8 misses

#### --policy=OPT

- 8 -> miss -> 8
- 7 -> miss -> 8 7
- 4 -> miss -> 8 7 4
- 2 -> miss -> 7 4 2
- 5 -> miss -> 7 4 5
- 4 -> hit  -> 7 4 5
- 7 -> hit  -> 7 4 5
- 3 -> miss -> 4 5 3
- 4 -> hit  -> 4 5 3
- 5 -> hit  -> 4 5 3

4 hits, 6 misses


### -s 2

#### --policy=FIFO

- 9 -> miss -> 9
- 9 -> hit  -> 9
- 0 -> miss -> 9 0
- 0 -> hit  -> 9 0
- 8 -> miss -> 9 0 8
- 7 -> miss -> 0 8 7
- 6 -> miss -> 8 7 6
- 3 -> miss -> 7 6 3
- 6 -> hit  -> 7 6 3 
- 6 -> hit  -> 7 6 3

4 hits, 6 misses

- 9 -> miss -> 9
- 9 -> hit  -> 9
- 0 -> miss -> 9 0
- 0 -> hit  -> 9 0
- 8 -> miss -> 9 0 8
- 7 -> miss -> 0 8 7
- 6 -> miss -> 8 7 6
- 3 -> miss -> 7 6 3
- 6 -> hit  -> 7 3 6
- 6 -> hit  -> 7 3 6

4 hits, 6 misses

- 9 -> miss -> 9
- 9 -> hit  -> 9
- 0 -> miss -> 9 0
- 0 -> hit  -> 9 0
- 8 -> miss -> 9 0 8
- 7 -> miss -> 9 0 7
- 6 -> miss -> 9 0 6
- 3 -> miss -> 9 6 3
- 6 -> hit  -> 9 6 3
- 6 -> hit  -> 9 6 3

4 hits 6 misses


## 2. worst-case address reference streams for the cache size 5

### For FIFO:

- 1 -> miss -> 1
- 2 -> miss -> 1 2
- 3 -> miss -> 1 2 3
- 4 -> miss -> 1 2 3 4
- 5 -> miss -> 1 2 3 4 5
- 6 -> miss -> 2 3 4 5 6
- 1 -> miss -> 3 4 5 6 1
- 2 -> miss -> 4 5 6 1 2
- 3 -> miss -> 5 6 1 2 3
- 4 -> miss -> 6 1 2 3 4
- ...

### For LRU

- 1 -> miss -> 1
- 2 -> miss -> 1 2
- 3 -> miss -> 1 2 3
- 4 -> miss -> 1 2 3 4
- 5 -> miss -> 1 2 3 4 5
- 6 -> miss -> 2 3 4 5 6
- 1 -> miss -> 3 4 5 6 1
-  ...
 
 ### For MRU

- 1 -> miss -> 1
- 2 -> miss -> 1 2
- 3 -> miss -> 1 2 3
- 4 -> miss -> 1 2 3 4
- 5 -> miss -> 1 2 3 4 5
- 6 -> miss -> 1 2 3 4 5
- 6 -> miss -> 1 2 3 4 6
- 5 -> miss -> 1 2 3 4 5
- 6 -> miss -> 1 2 3 4 6
- 5 -> miss -> 1 2 3 4 5
- 6 -> miss -> 1 2 3 4 6


- for these worst-case stream of addresses, to reach OPT algorithm
efficiency, they have to have cache size of at least one greater
than total number of unique numbers.

## 3. ./run <uniq> <total> <cache> | grep -E "policy|cache|FINALSTATS"

On average, ranking of tested policies based on performance are:
FIFO, LFU, LRU, CLOCK, OPT. FIFO most of the time ends up showing
the worst results, LRU and LFU are displaying more or less similar
results, with LRU more likely to be a better choice, and CLOCK, while
sometimes similar to LRU/LFU, if run enough times, shows slight dominance.
OPT shows its optimal nature with ease after running script multiple times.

## 4. ./local-stream 5 | grep -E "policy|cachesize|FINALSTATS"

When the size of the cache is less than amount of unique numbers in
the recurring loop, simulating spacial locality, LRU and FIFO hit 0 times,
while other algorithms work well. Once we increase the size to match the number
of total unique numbers both LRU and FIFO perform as well as other algorithms.
Clock algorithm, in similar scenario as above, doesn't do well, but just less
hits than OPT and RAND rather than no hits at all.

## 5. ./process-addresses 

16-entry TLB satisfies >99.8% of ls references

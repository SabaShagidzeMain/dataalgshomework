# a) Build the Huffman tree by hand: list every merge in order.
# b) Give the codeword length of each symbol and the total number of bits; compare with a fixed-length code.
# c) Complete huffman_cost(freqs): return the total number of bits of an optimal prefix code, using only a min-heap of weights — no tree, no codewords

import heapq, logging
logging.basicConfig(level=logging.DEBUG, format="%(message)s")
log = logging.getLogger(__name__)

def huffman_cost(freqs):
    if len(freqs) <= 1:
        return 0
    heap = list(freqs)
    heapq.heapify(heap)
    total = 0
    step = 0
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        merged = a + b
        total += merged
        step += 1
        log.debug("merge %d: %d + %d = %d   (running total %d)", step, a, b, merged, total)
        heapq.heappush(heap, merged)
    log.debug("final cost = %d", total)
    return total

huffman_cost([26, 17, 13, 9, 7, 4])
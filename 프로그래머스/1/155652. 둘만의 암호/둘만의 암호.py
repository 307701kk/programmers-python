def solution(s, skip, index):
    skip_set = set(skip)
    alphas = [chr(c) for c in range(ord('a'), ord('z') + 1) if chr(c) not in skip_set]
    total = len(alphas)
    pos = {ch: i for i, ch in enumerate(alphas)}
    return "".join(alphas[(pos[ch] + index) % total] for ch in s)
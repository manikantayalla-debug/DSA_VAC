# Check kth bit
n & (1 << k)

# Set kth bit
n |= (1 << k)

# Clear kth bit
n &= ~(1 << k)

# Toggle/Flip kth bit
n ^= (1 << k)

# Is power of 2
n > 0 and (n & (n - 1)) == 0

# Remove rightmost set bit
n &= (n - 1)

# Count set bits
n.bit_count()
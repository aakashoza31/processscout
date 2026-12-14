import sand3d as s3d
import math

OUTER_RADIUS = 19.05
INNER_RADIUS = 12.7
LENGTH = 250
CROSS_HOLE_RADIUS = 3.75
LARGE_BORE_RADIUS = 8
LARGE_BORE_DEPTH = 32
SHALLOW_BORE_RADIUS = 10
SHALLOW_BORE_DEPTH = 1.5
SIDE_OFFSET = 19.05

body = s3d.tube("Sleeve", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, LENGTH)
# The transverse axis is X and its center is at the sleeve's axial midpoint.
s3d.hole(body, 2 * CROSS_HOLE_RADIUS, on=s3d.Frame((0, 0, LENGTH / 2), normal=(1, 0, 0)))
s3d.hole(body, 2 * LARGE_BORE_RADIUS, depth=LARGE_BORE_DEPTH, on=s3d.Frame((-SIDE_OFFSET, 0, LENGTH / 2), normal=(1, 0, 0)))
s3d.hole(body, 2 * SHALLOW_BORE_RADIUS, depth=SHALLOW_BORE_DEPTH, on=s3d.Frame((SIDE_OFFSET - SHALLOW_BORE_DEPTH, 0, LENGTH / 2), normal=(1, 0, 0)))
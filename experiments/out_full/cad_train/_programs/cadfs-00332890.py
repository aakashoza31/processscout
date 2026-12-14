import sand3d as s3d
import math
PLATE_HALF_THICKNESS = 9.525
PLATE_DEPTH = 336.55
HOLE_RADIUS = 0.794
HOLE_DEPTH = 25.4
HALF_WIDTH = 180.18
plate = s3d.extrude("plate", s3d.rect(HALF_WIDTH * 2, PLATE_HALF_THICKNESS * 2), PLATE_DEPTH)
# Mirrored three-hole groups on the front (+Y) face; coordinates are (x, height) in millimetres.
HOLE_CENTERS = [(-92.87, 314.33), (-80.96, 327.03), (-104.78, 327.03), (92.87, 314.33), (80.96, 327.03), (104.78, 327.03)]
front = s3d.Frame((0, PLATE_HALF_THICKNESS, 0), normal=(0, -1, 0), up=(0, 0, 1))
for x, z in HOLE_CENTERS:
    s3d.hole(plate, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=front.move(x=x, z=z))
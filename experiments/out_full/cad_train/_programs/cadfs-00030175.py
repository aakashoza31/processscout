import sand3d as s3d
import math

MAIN_RADIUS = 9.525
MAIN_DEPTH = 212.725
NECK_RADIUS = 7.9375
NECK_DEPTH = 15.875
DRAFT_ANGLE = 3
HOLE_RADIUS = 3.175
HOLE_DEPTH = 25.4
HOLE_OFFSET = 200.025

body = s3d.cylinder("body", 2 * MAIN_RADIUS, MAIN_DEPTH)
neck_top_radius = NECK_RADIUS - NECK_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
neck = s3d.cone("neck", 2 * NECK_RADIUS, NECK_DEPTH, d2=2 * neck_top_radius)
s3d.at(neck, z=MAIN_DEPTH)
s3d.join(body, neck)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, MAIN_DEPTH - HOLE_OFFSET), normal=(0, 1, 0)))
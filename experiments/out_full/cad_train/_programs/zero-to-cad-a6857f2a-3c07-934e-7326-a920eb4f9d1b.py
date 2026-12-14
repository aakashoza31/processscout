import sand3d as s3d
import math

WIDTH = 20
LENGTH = 20
HEIGHT = 10
HOLE_RADIUS = 5
CUT_DEPTH = 2
TAPER_ANGLE = 30

block = s3d.box("Block", WIDTH, LENGTH, HEIGHT)
cutter = s3d.extrude("Tapered cutter", s3d.circle(2 * (HOLE_RADIUS - CUT_DEPTH * math.tan(math.radians(TAPER_ANGLE)))), CUT_DEPTH, taper=-TAPER_ANGLE)
s3d.at(cutter, z=HEIGHT - CUT_DEPTH)
s3d.cut(block, cutter)
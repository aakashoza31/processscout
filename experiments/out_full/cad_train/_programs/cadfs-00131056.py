import sand3d as s3d
import math

INNER_RADIUS = 9.3
OUTER_RADIUS = 12.92
HEIGHT = 4.09
SEGMENT_COUNT = 128
# Rounded radial-height vertices of the recessed patch boundary.
RECESS_START = (12.04, 0.99)
RECESS_LOWER_OUTER = (11.62, 0.63)
RECESS_UPPER_INNER = (9.89, 2.59)
RECESS_END = (10.30, 2.96)
RECESS_ANGLE = 30.0

ring = s3d.revolve("RevolvedRing", [(INNER_RADIUS, 0), (OUTER_RADIUS, 0), (INNER_RADIUS, HEIGHT)])
section = s3d.poly([(0, RECESS_LOWER_OUTER[1]), RECESS_LOWER_OUTER, RECESS_START, RECESS_END, RECESS_UPPER_INNER, (0, RECESS_UPPER_INNER[1])])
left_frame = s3d.Frame(normal=(math.sin(math.radians(RECESS_ANGLE / 2)), -math.cos(math.radians(RECESS_ANGLE / 2)), 0), up=(0, 0, 1))
right_frame = s3d.Frame(normal=(-math.sin(math.radians(RECESS_ANGLE / 2)), -math.cos(math.radians(RECESS_ANGLE / 2)), 0), up=(0, 0, 1))
cutter = s3d.loft("RecessCutter", s3d.at(section, on=left_frame), s3d.at(section, on=right_frame))
s3d.cut(ring, cutter)

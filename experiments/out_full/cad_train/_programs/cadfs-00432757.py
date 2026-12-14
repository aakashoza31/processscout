import sand3d as s3d
import math

RADIUS = 15.875
TOTAL_LENGTH = 114.3
START_OFFSET = 12.7
START_CHAMFER = 3.175
END_CHAMFER = 1.5875
CHORD_HEIGHT = 14.2875
CUT_DEPTH = 14.2113
CUT_OVERRUN = 4.7625

AXIS_START = -TOTAL_LENGTH / 2
AXIS_END = TOTAL_LENGTH / 2
CHORD_HALF = math.sqrt(RADIUS ** 2 - CHORD_HEIGHT ** 2)
CHORD_ANGLE = math.degrees(math.acos(CHORD_HEIGHT / RADIUS))
shaft = s3d.revolve("shaft", [(0, AXIS_START), (RADIUS - START_CHAMFER, AXIS_START), (RADIUS, AXIS_START + START_CHAMFER), (RADIUS, AXIS_END - END_CHAMFER), (RADIUS - END_CHAMFER, AXIS_END), (0, AXIS_END)])
shaft = s3d.at(shaft, ry=90, z=RADIUS)
segment_profile = s3d.poly([(-CHORD_HEIGHT, CHORD_HALF), (-CHORD_HEIGHT, -CHORD_HALF), s3d.arc(center=(0, 0), r=RADIUS, start=180-CHORD_ANGLE, end=180+CHORD_ANGLE)])
cutter = s3d.extrude("segment_cut", segment_profile, CUT_DEPTH + CUT_OVERRUN)
cutter = s3d.at(cutter, x=AXIS_END - CUT_DEPTH, ry=90)
s3d.cut(shaft, cutter)
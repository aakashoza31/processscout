import sand3d as s3d
import math
RADIUS = 114.3
PLATE_DEPTH = 1.5875
OFFSET = 25.4
TOP_HALF_WIDTH = 6.35
TOP_CHORD_Y = 111.125
TOP_ARC_Y = 114.12
# The source's reversed diagonal angle intervals are not traversed; this is the uninterrupted arc and top interruption.
outline = [(0, 0), (RADIUS, 0), s3d.arc(center=(0, 0), r=RADIUS, start=0, end=math.degrees(math.atan2(TOP_ARC_Y, TOP_HALF_WIDTH))), (TOP_HALF_WIDTH, TOP_ARC_Y), (TOP_HALF_WIDTH, TOP_CHORD_Y), (0, TOP_CHORD_Y)]
plate = s3d.extrude("QuarterCircularPlate", s3d.poly(outline), PLATE_DEPTH)
s3d.at(plate, x=-RADIUS / 2, y=-TOP_CHORD_Y / 2)

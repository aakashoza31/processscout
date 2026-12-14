import sand3d as s3d
import math

OUTER_RADIUS = 25.75
INNER_RADIUS = OUTER_RADIUS - 5.0
THICKNESS = 5.0
NOTCH_RADIUS = 0.5
GAP_START = 64.07
GAP_END = 46.0
NOTCH_COUNT = 10

ring = s3d.extrude("C_ring", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(ring, 2 * INNER_RADIUS)
a = (40 * math.cos(math.radians(GAP_END)), 40 * math.sin(math.radians(GAP_END)))
b = (40 * math.cos(math.radians(GAP_START)), 40 * math.sin(math.radians(GAP_START)))
gap = s3d.extrude("opening", s3d.poly([(0, 0), a, b]), THICKNESS)
s3d.cut(ring, gap)
tool = s3d.at(s3d.cylinder("notch_tool", 2 * NOTCH_RADIUS, THICKNESS + 2), z=-1)
tools = s3d.at(tool, on=s3d.ring(NOTCH_COUNT, OUTER_RADIUS, start=180, angle=324))
s3d.cut(ring, tools)
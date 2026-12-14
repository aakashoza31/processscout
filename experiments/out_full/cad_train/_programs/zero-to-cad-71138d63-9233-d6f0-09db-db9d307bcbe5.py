import sand3d as s3d
import math

BASE_RADIUS = 20.0
BASE_THICKNESS = 5.0
KNOB_HEIGHT = 30.0
KNOB_RADIUS = 15.0
KNURL_DEPTH = 1.0
KNURL_WIDTH = 2.0
KNURL_SPACING = 5.0
HOLE_DIAMETER = 6.0
CHAMFER = 0.5

TOP_Z = BASE_THICKNESS + KNOB_HEIGHT + 2
NUM_KNURLS = int(2 * math.pi * KNOB_RADIUS / (KNURL_WIDTH + KNURL_SPACING))
ARC_RADIUS = math.hypot(47.5, 7.5)
profile = s3d.poly([
    (BASE_RADIUS, 0),
    (BASE_RADIUS, BASE_THICKNESS),
    s3d.arc(center=(-27.5, 12.5), r=ARC_RADIUS, start=-8.97, end=27.9),
    (KNOB_RADIUS, TOP_Z - CHAMFER),
    (KNOB_RADIUS - CHAMFER, TOP_Z),
    (HOLE_DIAMETER / 2 + CHAMFER, TOP_Z),
    (HOLE_DIAMETER / 2, TOP_Z - CHAMFER),
    (HOLE_DIAMETER / 2, 0),
])
knob = s3d.revolve("Knob", profile)
knurls = s3d.at(
    s3d.box("Knurl cutter", KNURL_WIDTH, KNURL_DEPTH, KNURL_DEPTH * 2),
    on=s3d.ring(NUM_KNURLS, KNOB_RADIUS - KNURL_DEPTH / 2),
    z=TOP_Z - KNURL_DEPTH,
)
s3d.cut(knob, knurls)
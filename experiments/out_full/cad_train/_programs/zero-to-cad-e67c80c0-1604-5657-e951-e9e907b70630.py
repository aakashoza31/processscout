import sand3d as s3d
import math

SHANK_RADIUS = 5.0
SHANK_LENGTH = 30.0
HEAD_RADIUS = 9.0
HEAD_LENGTH = 8.0
TIP_RADIUS = 2.0
TAPER_LENGTH = 5.0
KNURL_WIDTH = 2.0
KNURL_DEPTH = 0.8
KNURL_COUNT = 10
HOLE_DIAMETER = 2.0
HOLE_DEPTH = 6.0
CHAMFER = 0.3
HOLE_OFFSETS = [(10.0, 0.0), (-10.0, 0.0), (0.0, 10.0), (0.0, -10.0)]

body = s3d.join(
    s3d.cylinder("shank", 2 * SHANK_RADIUS, SHANK_LENGTH),
    s3d.at(s3d.cylinder("head", 2 * HEAD_RADIUS, HEAD_LENGTH), z=SHANK_LENGTH),
    s3d.at(s3d.cone("taper", 2 * TIP_RADIUS, TAPER_LENGTH, d2=2 * HEAD_RADIUS), z=SHANK_LENGTH + HEAD_LENGTH),
)
s3d.chamfer(body, CHAMFER, edges="all", angle=30.0)
cutter_depth = KNURL_DEPTH + CHAMFER
knurl_tool = s3d.box("knurl cutter", KNURL_WIDTH, KNURL_DEPTH, cutter_depth)
knurl_tools = s3d.at(knurl_tool, on=s3d.ring(KNURL_COUNT, SHANK_RADIUS), z=SHANK_LENGTH + HEAD_LENGTH + TAPER_LENGTH - cutter_depth)
s3d.cut(body, knurl_tools)

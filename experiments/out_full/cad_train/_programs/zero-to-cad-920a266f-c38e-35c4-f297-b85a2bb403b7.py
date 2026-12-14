import sand3d as s3d
import math

BRACKET_WIDTH = 80.0
BRACKET_DEPTH = 60.0
BRACKET_THICKNESS = 8.0
BRACKET_OUTER_FILLET = 2.0
BRACKET_CHAMFER = 1.5
SOCKET_WIDTH = 30.0
SOCKET_HEIGHT = 20.0
SOCKET_DEPTH = 12.0
SOCKET_CHAMFER = 0.8
SOCKET_EDGE_FILLET = 1.0
RIB_COUNT = 5
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0
RIB_THICKNESS = 2.0

bracket_profile = s3d.poly([
    (-BRACKET_WIDTH / 2, -BRACKET_DEPTH / 2),
    (BRACKET_WIDTH / 2, -BRACKET_DEPTH / 2),
    (BRACKET_WIDTH / 2, BRACKET_DEPTH / 4),
    s3d.arc(center=(0, -4.5), r=44.5, start=math.degrees(math.atan2(19.5, 40)), end=math.degrees(math.atan2(19.5, -40)))
], fillet=BRACKET_OUTER_FILLET)
bracket = s3d.extrude("HeatSinkBracket", bracket_profile, BRACKET_THICKNESS)
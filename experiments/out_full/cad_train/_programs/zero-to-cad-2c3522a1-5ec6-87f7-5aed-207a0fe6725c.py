import sand3d as s3d
import math

BODY_RADIUS = 30.0
BODY_LENGTH = 70.0
WALL_THICKNESS = 5.0
BULGE_EXTRA = 10.0
VENT_WIDTH = 12.0
VENT_HEIGHT = 20.0
VENT_OFFSET = 35.0
VENT_DEPTH = WALL_THICKNESS + 2.0
PIN_HOLE_DIAMETER = 8.0
PIN_HOLE_DEPTH = 15.0
CHAMFER_DISTANCE = 2.0

arc_half_height = BODY_LENGTH * 0.1
arc_center_radius = ((BODY_RADIUS + BULGE_EXTRA) ** 2 - BODY_RADIUS ** 2 - arc_half_height ** 2) / (2 * BULGE_EXTRA)
arc_radius = BODY_RADIUS + BULGE_EXTRA - arc_center_radius
arc_start = math.degrees(math.atan2(-arc_half_height, BODY_RADIUS - arc_center_radius))
arc_end = math.degrees(math.atan2(arc_half_height, BODY_RADIUS - arc_center_radius))
body = s3d.revolve("body", [
    (BODY_RADIUS, 0),
    (BODY_RADIUS, BODY_LENGTH * 0.4),
    s3d.arc(center=(arc_center_radius, BODY_LENGTH * 0.5), r=arc_radius, start=arc_start, end=arc_end),
    (BODY_RADIUS, BODY_LENGTH - CHAMFER_DISTANCE),
    (BODY_RADIUS - CHAMFER_DISTANCE, BODY_LENGTH),
    (BODY_RADIUS - WALL_THICKNESS + CHAMFER_DISTANCE, BODY_LENGTH),
    (BODY_RADIUS - WALL_THICKNESS, BODY_LENGTH - CHAMFER_DISTANCE),
    (BODY_RADIUS - WALL_THICKNESS, 0),
])
vent_center_x = BODY_RADIUS + BULGE_EXTRA / 2 - VENT_DEPTH / 2
vent = s3d.at(s3d.box("vent_tool", VENT_DEPTH, VENT_WIDTH, VENT_HEIGHT), x=vent_center_x, z=VENT_OFFSET - VENT_HEIGHT / 2)
s3d.cut(body, vent)

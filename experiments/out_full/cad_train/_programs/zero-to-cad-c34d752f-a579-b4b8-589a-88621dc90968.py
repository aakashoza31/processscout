import sand3d as s3d
import math

CAP_HEIGHT = 40.0
OUTER_RADIUS = 30.0
WALL_THICKNESS = 5.0
LIP_HEIGHT = 8.0
LIP_TAPER = 2.0
VENT_DIAMETER = 6.0
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.0
KNURL_SPACING = 8.0
CHAMFER_DIST = 1.0

inner_radius = OUTER_RADIUS - WALL_THICKNESS
lip_base_radius = inner_radius - LIP_TAPER
knurl_count = max(6, int(2 * math.pi * OUTER_RADIUS / KNURL_SPACING))
cavity_floor_height = CAP_HEIGHT - LIP_HEIGHT - WALL_THICKNESS
cavity_cutter_radius = inner_radius - CHAMFER_DIST

lower = s3d.cone("tapered lower", lip_base_radius * 2, LIP_HEIGHT, d2=inner_radius * 2)
body = s3d.at(s3d.cylinder("body", inner_radius * 2, CAP_HEIGHT - 2 * LIP_HEIGHT), z=LIP_HEIGHT)
s3d.join(lower, body)
rim = s3d.at(s3d.tube("rim", OUTER_RADIUS * 2, inner_radius * 2, LIP_HEIGHT), z=CAP_HEIGHT - LIP_HEIGHT)
s3d.join(lower, rim)
s3d.hole(lower, VENT_DIAMETER, on=(0, 0))
cavity = s3d.at(s3d.cylinder("cavity tool", cavity_cutter_radius * 2, CAP_HEIGHT), z=cavity_floor_height)
s3d.cut(lower, cavity)
slot = s3d.box("knurl tool", KNURL_DEPTH, KNURL_WIDTH, CAP_HEIGHT)
slots = s3d.at(slot, on=s3d.ring(knurl_count, OUTER_RADIUS - KNURL_DEPTH / 2))
s3d.cut(lower, slots)
s3d.chamfer(lower, CHAMFER_DIST, edges="top", angle=30)

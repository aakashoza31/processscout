import sand3d as s3d
import math

CAP_OUTER_DIAMETER = 60.0
CAP_BODY_HEIGHT = 30.0
CAP_FLANGE_HEIGHT = 8.0
WALL_THICKNESS = 4.0
LIP_EXTRA_DIAMETER = 12.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
GROOVE_CENTER_HEIGHT = CAP_BODY_HEIGHT - 6.0
KNURL_PITCH = 6.0
KNURL_HEIGHT = 2.0
KNURL_WIDTH = 2.0
KNURL_DEPTH = 3.0
CHAMFER_SIZE = 1.0

outer_radius = CAP_OUTER_DIAMETER / 2.0
inner_radius = outer_radius - WALL_THICKNESS
flange_radius = outer_radius + LIP_EXTRA_DIAMETER / 2.0
knurl_count = max(6, int((2 * math.pi * outer_radius) // KNURL_PITCH))
knurl_overlap = 0.5

cap = s3d.cylinder("cap", CAP_OUTER_DIAMETER, CAP_BODY_HEIGHT)
flange = s3d.at(s3d.cylinder("flange", 2 * flange_radius, CAP_FLANGE_HEIGHT), z=CAP_BODY_HEIGHT)
s3d.join(cap, flange)
interior = s3d.cylinder("interior", 2 * inner_radius, CAP_BODY_HEIGHT + CAP_FLANGE_HEIGHT)
s3d.cut(cap, interior)
s3d.chamfer(cap, CHAMFER_SIZE)
teeth = s3d.at(s3d.box("knurl tooth", KNURL_WIDTH, KNURL_DEPTH, KNURL_HEIGHT), z=CAP_BODY_HEIGHT / 2)
teeth = s3d.at(teeth, on=s3d.ring(knurl_count, outer_radius + KNURL_HEIGHT / 2 - knurl_overlap))
s3d.join(cap, teeth)
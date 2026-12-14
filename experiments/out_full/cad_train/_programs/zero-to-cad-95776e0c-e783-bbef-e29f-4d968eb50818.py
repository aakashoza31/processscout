import sand3d as s3d
import math

GEAR_HEIGHT = 30.0
CONE_BOTTOM_RADIUS = 40.0
CONE_TOP_RADIUS = 12.0
FLANGE_RADIUS = 45.0
FLANGE_THICKNESS = 5.0
SHAFT_HOLE_DIAMETER = 10.0
TAP_DIAMETER = 8.0
TAP_LENGTH = 15.0
RECESS_DEPTH = 4.0
NUM_TEETH = 20
TOOTH_RADIAL_DEPTH = 3.0
CHAMFER_SIZE = 1.0

body = s3d.extrude("gear_body", s3d.circle(CONE_BOTTOM_RADIUS * 2), GEAR_HEIGHT, taper=math.degrees(math.atan((CONE_BOTTOM_RADIUS - CONE_TOP_RADIUS) / GEAR_HEIGHT)))
flange = s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS)
s3d.join(body, flange)
s3d.hole(body, SHAFT_HOLE_DIAMETER, depth=GEAR_HEIGHT + FLANGE_THICKNESS)
recess = s3d.extrude("recess", s3d.polygon(NUM_TEETH * 2, (CONE_TOP_RADIUS + TOOTH_RADIAL_DEPTH) * 2), RECESS_DEPTH)
s3d.cut(body, s3d.at(recess, z=GEAR_HEIGHT - RECESS_DEPTH * 2))
s3d.chamfer(body, CHAMFER_SIZE, angle=1)
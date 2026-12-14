import sand3d as s3d
import math

OUTER_RADIUS = 40.0
INNER_RADIUS_BOTTOM = 20.0
THICKNESS = 10.0
CONE_ANGLE_DEG = 30.0
CHAMFER_DISTANCE = 2.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = THICKNESS * 0.6
RIB_START_Z = THICKNESS * 0.2
RIB_WIDTH = 5.0
SET_SCREW_DIAMETER = 5.0
NUM_RIBS = 6

inner_radius_top = INNER_RADIUS_BOTTOM - THICKNESS * math.tan(math.radians(CONE_ANGLE_DEG))
body = s3d.cylinder("Spacer", 2 * OUTER_RADIUS, THICKNESS)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)
bore = s3d.cone("inner bore tool", 2 * INNER_RADIUS_BOTTOM, THICKNESS, d2=2 * inner_radius_top)
s3d.cut(body, bore)
rib = s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(NUM_RIBS, OUTER_RADIUS - RIB_THICKNESS / 2), z=RIB_START_Z)
s3d.join(body, ribs)
s3d.hole(body, SET_SCREW_DIAMETER, on=(OUTER_RADIUS, 0))
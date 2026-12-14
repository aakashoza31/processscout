import sand3d as s3d
import math

KNOB_OUTER_RADIUS = 25.0
KNOB_TOP_RADIUS = 15.0
KNOB_BODY_HEIGHT = 30.0
CENTRAL_HOLE_RADIUS = 5.0
RIB_COUNT = 8
RIB_WIDTH = 4.0
RIB_DEPTH = 3.0
RIB_HEIGHT = KNOB_BODY_HEIGHT
CHAMFER_DISTANCE = 1.0

body = s3d.extrude("Knob", s3d.circle(KNOB_OUTER_RADIUS * 2), KNOB_BODY_HEIGHT, taper=math.degrees(math.atan((KNOB_OUTER_RADIUS - KNOB_TOP_RADIUS) / KNOB_BODY_HEIGHT)))
ribs = s3d.at(s3d.box("rib", RIB_DEPTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, KNOB_OUTER_RADIUS - RIB_DEPTH / 2))
s3d.join(body, ribs)
s3d.hole(body, CENTRAL_HOLE_RADIUS * 2)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")
import sand3d as s3d
import math

KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 20.0
CENTRAL_HOLE_RADIUS = 8.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_DEPTH = 5.0
RIB_COUNT = 12
SHAFT_RADIUS = 10.0
SHAFT_EXTENSION_HEIGHT = 10.0
CHAMFER_DISTANCE = 0.5
BOOLEAN_OVERLAP = 0.01

body = s3d.extrude("knob", s3d.circle(KNOB_OUTER_RADIUS * 2), KNOB_HEIGHT)
tab = s3d.at(s3d.box("protrusion", KNOB_OUTER_RADIUS * 0.6, KNOB_OUTER_RADIUS * 0.4, KNOB_HEIGHT), x=KNOB_OUTER_RADIUS * 0.3)
s3d.join(body, tab)
s3d.hole(body, CENTRAL_HOLE_RADIUS * 2)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), on=s3d.ring(RIB_COUNT, KNOB_OUTER_RADIUS).move(z=KNOB_HEIGHT / 2 - RIB_HEIGHT / 2 + RIB_DEPTH / 2))
s3d.join(body, ribs)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_EXTENSION_HEIGHT + BOOLEAN_OVERLAP), z=-SHAFT_EXTENSION_HEIGHT + BOOLEAN_OVERLAP / 2)
s3d.join(body, shaft)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")
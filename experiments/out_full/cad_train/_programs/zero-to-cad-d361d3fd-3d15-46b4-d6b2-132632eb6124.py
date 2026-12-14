import sand3d as s3d
import math

KNOB_RADIUS = 20.0
KNOB_HEIGHT = 15.0
FILLET_RADIUS = 1.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
SHAFT_RADIUS = 6.0
SHAFT_FLAT_WIDTH = 8.0
SHAFT_LENGTH = 12.0
RING_CLEARANCE = 0.3
RING_OUTER_RADIUS = SHAFT_RADIUS + 3.0
RING_HEIGHT = 4.0

knob = s3d.cylinder("Knob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
s3d.fillet(knob, FILLET_RADIUS, edges="top bottom")
rib = s3d.box("External rib", RIB_THICKNESS, RIB_WIDTH, KNOB_HEIGHT - 2.0)
rib = s3d.at(rib, x=KNOB_RADIUS - RIB_THICKNESS / 2 + RIB_THICKNESS / 2, z=1.0)
s3d.join(knob, rib)
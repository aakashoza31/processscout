import sand3d as s3d
import math

OUTER_RADIUS = 25.0
KNOB_HEIGHT = 30.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 8.0
RIB_COUNT = 12
BORE_RADIUS = 6.0
CHAMFER_DISTANCE = 1.0

body = s3d.cylinder("knob", OUTER_RADIUS * 2, KNOB_HEIGHT)
rib_center_radius = OUTER_RADIUS - RIB_THICKNESS / 2
rib = s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, KNOB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(body, ribs)
s3d.hole(body, BORE_RADIUS * 2)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=45)

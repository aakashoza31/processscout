import sand3d as s3d

KNOB_MAX_RADIUS = 30.0
KNOB_MIN_RADIUS = 25.0
KNOB_HEIGHT = 20.0
RIB_COUNT = 12
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
RIB_OVERLAP = 0.5
CHAMFER_DISTANCE = 0.8

body = s3d.cone("Knob", KNOB_MAX_RADIUS * 2, KNOB_HEIGHT, d2=KNOB_MIN_RADIUS * 2)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all", angle=30)
mid_radius = (KNOB_MAX_RADIUS + KNOB_MIN_RADIUS) / 2
rib = s3d.box("Grip rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, x=mid_radius + RIB_THICKNESS / 2 - RIB_OVERLAP, z=KNOB_HEIGHT / 2, on=s3d.ring(RIB_COUNT, 0))
s3d.join(body, ribs)
import sand3d as s3d

BODY_DIAMETER = 40.0
BODY_HEIGHT = 60.0
BASE_THICKNESS = 10.0
BASE_DIAMETER = 70.0
VENT_DIAMETER = 8.0
VENT_DEPTH = 20.0
RIB_THICKNESS = 5.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 30.0
CHAMFER_DISTANCE = 1.0

base = s3d.cylinder("valve", BASE_DIAMETER, BASE_THICKNESS)
body = s3d.at(s3d.cylinder("body", BODY_DIAMETER, BODY_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, body)
rib = s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(4, BASE_DIAMETER / 2 - RIB_THICKNESS / 2), z=0)
s3d.join(base, ribs)
cavity = s3d.at(s3d.cylinder("vent cavity", VENT_DIAMETER, VENT_DEPTH + 2.0), z=BASE_THICKNESS + BODY_HEIGHT - VENT_DEPTH - 10.0)
s3d.cut(base, cavity)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
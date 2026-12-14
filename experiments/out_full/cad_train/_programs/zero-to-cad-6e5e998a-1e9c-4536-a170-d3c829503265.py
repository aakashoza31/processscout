import sand3d as s3d

BASE_RADIUS = 30.0
BASE_HEIGHT = 20.0
SHAFT_RADIUS = 10.0
SHAFT_HEIGHT = 15.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
RIB_COUNT = 8
CHAMFER_SIZE = 1.0
GRIP_HOLE_DIAMETER = 6.0

base = s3d.cylinder("Knob", BASE_RADIUS * 2, BASE_HEIGHT)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, BASE_HEIGHT), on=s3d.ring(RIB_COUNT, BASE_RADIUS - RIB_THICKNESS / 2))
s3d.join(base, ribs)
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, shaft)
s3d.hole(base, GRIP_HOLE_DIAMETER)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
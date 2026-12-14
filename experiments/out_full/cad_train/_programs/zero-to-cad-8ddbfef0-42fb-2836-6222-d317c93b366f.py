import sand3d as s3d

FOOT_LENGTH = 80.0
FOOT_WIDTH = 60.0
BASE_HEIGHT = 10.0
SHOULDER_LENGTH = 40.0
SHOULDER_WIDTH = 30.0
SHOULDER_HEIGHT = 5.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
CHAMFER_SIZE = 2.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 3.0
RIB_OFFSET = 10.0

base = s3d.extrude("base", s3d.rect(FOOT_LENGTH, FOOT_WIDTH), BASE_HEIGHT)
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")
shoulder = s3d.at(s3d.box("shoulder", SHOULDER_LENGTH, SHOULDER_WIDTH, SHOULDER_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, shoulder)
rib = s3d.box("rib", RIB_THICKNESS, FOOT_WIDTH - 2 * RIB_OFFSET, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(2, 1, FOOT_LENGTH - RIB_THICKNESS), z=BASE_HEIGHT - RIB_HEIGHT / 2)
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
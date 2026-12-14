import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_HEIGHT = 10.0
SHOULDER_LENGTH = 40.0
SHOULDER_WIDTH = 30.0
SHOULDER_HEIGHT = 20.0
RIB_LENGTH = 60.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 8.0
RIB_OFFSET = 2.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 12.0
HOLE_SPACING = 20.0
CHAMFER_SIZE = 0.8

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
shoulder = s3d.at(s3d.box("Shoulder", SHOULDER_LENGTH, SHOULDER_WIDTH, SHOULDER_HEIGHT), z=BASE_HEIGHT)
top = shoulder.face("top")
s3d.join(base, shoulder)
rib_center_y = BASE_WIDTH / 2 - RIB_THICKNESS / 2 + RIB_OFFSET
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=rib_center_y)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH + CHAMFER_SIZE * 2, on=s3d.grid(3, 1, HOLE_SPACING, on=top))
s3d.chamfer(base, CHAMFER_SIZE)
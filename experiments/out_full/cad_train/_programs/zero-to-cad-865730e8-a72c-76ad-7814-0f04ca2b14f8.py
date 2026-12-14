import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 60.0
BASE_THICKNESS = 5.0
FRAME_INNER_WIDTH = 60.0
FRAME_INNER_LENGTH = 40.0
FRAME_HEIGHT = 8.0
CLEARANCE_HOLE_DIAMETER = 3.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 10.0
RIB_DEPTH = 2.0

plate = s3d.extrude("base and raised frame", s3d.rect(BASE_WIDTH, BASE_LENGTH), BASE_THICKNESS)
frame = s3d.at(s3d.extrude("frame", s3d.rect(BASE_WIDTH, BASE_LENGTH), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(plate, frame)
s3d.pocket(plate, s3d.rect(FRAME_INNER_WIDTH, FRAME_INNER_LENGTH), depth=BASE_THICKNESS + FRAME_HEIGHT, on=plate.face("top"))
rib = s3d.at(s3d.extrude("cross rib", s3d.rect(BASE_WIDTH, RIB_WIDTH), RIB_DEPTH), z=BASE_THICKNESS + FRAME_HEIGHT)
s3d.chamfer(rib, CHAMFER_SIZE, edges="top")
s3d.join(plate, rib)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.Frame((0, 0, 0), normal=(0, 1, 0)))
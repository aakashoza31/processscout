import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
CHAMFER_SIZE = 0.5
FRAME_SIDE = 40.0
FRAME_HEIGHT = 8.0
FRAME_THICKNESS = 3.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_MARGIN = 5.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 12.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
frame = s3d.extrude("Frame", s3d.polygon(3, FRAME_SIDE), FRAME_HEIGHT, on=base.face("top").turn(rz=90))
inner = s3d.extrude("Frame opening", s3d.polygon(3, FRAME_SIDE - 2 * FRAME_THICKNESS), FRAME_HEIGHT, on=base.face("top").turn(rz=90))
s3d.cut(frame, inner)
s3d.join(base, frame)
rib_length = BASE_LENGTH - 2 * RIB_MARGIN
rib = s3d.extrude("Rib", s3d.rect(rib_length, RIB_WIDTH), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(4, 0).move(z=BASE_THICKNESS))
s3d.join(base, ribs)
s3d.hole(base, HOLE_DIAMETER, on=[(HOLE_OFFSET, HOLE_OFFSET), (-HOLE_OFFSET, HOLE_OFFSET), (HOLE_OFFSET, -HOLE_OFFSET), (-HOLE_OFFSET, -HOLE_OFFSET), (0, 0)])
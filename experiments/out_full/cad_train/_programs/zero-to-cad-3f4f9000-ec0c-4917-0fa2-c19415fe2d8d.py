import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 6.0
FRAME_HEIGHT = 8.0
FRAME_THICKNESS = 4.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_ROW_OFFSET = 20.0
CHAMFER_SIZE = 0.5
BASE_CORNER_RADIUS = 1.0

plate = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
outer = s3d.at(s3d.extrude("Frame", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(plate, outer)
opening = s3d.at(s3d.extrude("Opening", s3d.rect(BASE_LENGTH - 2 * FRAME_THICKNESS, BASE_WIDTH - 2 * FRAME_THICKNESS, chamfer=CHAMFER_SIZE), FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.cut(plate, opening)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(8, 1, HOLE_SPACING).move(x=HOLE_SPACING / 2, y=0))
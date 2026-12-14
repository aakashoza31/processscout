import sand3d as s3d

BASE_LENGTH = 70.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 5.0
CHAMFER_SIZE = 0.8
CLEARANCE_HOLE_DIAMETER = 4.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 15.0

plate = s3d.extrude("base_plate", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
hole_frames = s3d.grid(2, 2, BASE_LENGTH - 2 * HOLE_OFFSET_X, BASE_WIDTH - 2 * HOLE_OFFSET_Y)
hole_frames += s3d.grid(2, 1, BASE_LENGTH - 2 * HOLE_OFFSET_X, 0).move(y=0)
hole_frames += s3d.grid(1, 2, 0, BASE_WIDTH - 2 * HOLE_OFFSET_Y)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=hole_frames)
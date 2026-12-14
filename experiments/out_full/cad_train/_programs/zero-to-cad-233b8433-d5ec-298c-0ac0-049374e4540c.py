import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
FRAME_HEIGHT = 15.0
FRAME_THICKNESS = 4.0
CHAMFER_SIZE = 1.5
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
NUM_HOLES = 6
PAD_WIDTH = 5.0
PAD_HEIGHT = 2.0
PAD_ARRAY_SPACING_X = BASE_LENGTH / 2 - 10
PAD_ARRAY_SPACING_Y = BASE_WIDTH / 2 - 10

base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
frame_outer = s3d.extrude("frame", s3d.rect(BASE_LENGTH - 2 * FRAME_THICKNESS, BASE_WIDTH - 2 * FRAME_THICKNESS), FRAME_HEIGHT)
frame_outer = s3d.at(frame_outer, z=BASE_THICKNESS)
s3d.join(base, frame_outer)
s3d.pocket(base, s3d.rect(BASE_LENGTH - 4 * FRAME_THICKNESS, BASE_WIDTH - 4 * FRAME_THICKNESS), depth=BASE_THICKNESS, on=base.face("top"))
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(y=-(BASE_WIDTH / 2 - FRAME_THICKNESS / 2)))
pads = s3d.at(s3d.box("pad", PAD_WIDTH, PAD_WIDTH, PAD_HEIGHT), on=s3d.grid(2, 2, PAD_ARRAY_SPACING_X, PAD_ARRAY_SPACING_Y), z=-PAD_HEIGHT)
s3d.join(base, pads)

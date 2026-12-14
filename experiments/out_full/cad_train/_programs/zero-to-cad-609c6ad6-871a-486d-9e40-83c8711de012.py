import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 8.0
STEP_LENGTH = 60.0
STEP_WIDTH = 30.0
STEP_HEIGHT = 4.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
CHAMFER_DISTANCE = 0.8
RIB_WIDTH = 6.0
RIB_HEIGHT = BASE_THICKNESS / 2.0
RIB_LENGTH = BASE_LENGTH - 10.0

plate = s3d.box("Part", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("top"))
hole_frames = s3d.grid(3, 1, HOLE_SPACING_X).move(y=HOLE_SPACING_Y)
hole_frames += s3d.grid(3, 1, HOLE_SPACING_X).move(y=-HOLE_SPACING_Y)
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames)
s3d.hole(plate, HOLE_DIAMETER, on=(0, 0))
ribs = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, 2, 0, BASE_WIDTH / 2.0).move(z=-RIB_HEIGHT))
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")
import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 40.0
WALL_THICKNESS = 4.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 8.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_MARGIN = WALL_THICKNESS + 2.0

INNER_LENGTH = OUTER_LENGTH - 2 * WALL_THICKNESS
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - WALL_THICKNESS
RIB_Y = -(OUTER_WIDTH / 2 - WALL_THICKNESS - RIB_THICKNESS / 2)
DX = OUTER_LENGTH / 2 - HOLE_MARGIN
DZ = OUTER_HEIGHT / 2 - HOLE_MARGIN

case = s3d.box("Result", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
s3d.pocket(case, s3d.rect(INNER_LENGTH, INNER_WIDTH), depth=INNER_HEIGHT, on=case.face("top"))
rib = s3d.at(s3d.box("Rib", INNER_LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=RIB_Y, z=WALL_THICKNESS)
s3d.join(case, rib)
s3d.chamfer(case, CHAMFER_DISTANCE, edges="top")
hole_frames = [
    s3d.Frame((DX, OUTER_WIDTH / 2, OUTER_HEIGHT - DZ), normal=(0, -1, 0), up=(0, 0, 1)),
    s3d.Frame((-DX, OUTER_WIDTH / 2, OUTER_HEIGHT - DZ), normal=(0, -1, 0), up=(0, 0, 1)),
    s3d.Frame((-DX, OUTER_WIDTH / 2, DZ), normal=(0, -1, 0), up=(0, 0, 1)),
    s3d.Frame((DX, OUTER_WIDTH / 2, DZ), normal=(0, -1, 0), up=(0, 0, 1)),
]
s3d.hole(case, HOLE_DIAMETER, depth=OUTER_WIDTH, on=hole_frames)

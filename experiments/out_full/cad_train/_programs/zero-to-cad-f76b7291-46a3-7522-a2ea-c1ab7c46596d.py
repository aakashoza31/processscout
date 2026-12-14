import sand3d as s3d
BASE_LENGTH = 80
BASE_WIDTH = 60
BASE_THICKNESS = 8
POCKET_LENGTH = 50
POCKET_WIDTH = 30
POCKET_DEPTH = 4
HOLE_DIAMETER = 5
HOLE_CENTER_RADIUS = 20
CHAMFER_SIZE = 1
RIB_HEIGHT = 2
RIB_WIDTH = 6
RIB_SPACING = 15
NUM_RIBS = int(BASE_LENGTH // RIB_SPACING)

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.pocket(base, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH + BASE_THICKNESS / 4, on=base.face("top"))
island = s3d.at(s3d.cylinder("Pocket island", POCKET_WIDTH / 2, POCKET_DEPTH), on=base.face("top"), z=-POCKET_DEPTH)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(3, HOLE_CENTER_RADIUS, start=0, angle=240))
s3d.chamfer(base, CHAMFER_SIZE, angle=1)
import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 10.0
CENTRAL_HOLE_RADIUS = 8.0
CHAMFER_DIST = 1.0
HOLE_DIA = 5.0
HOLE_DEPTH = BASE_THICKNESS + 2.0
HOLE_OFFSET = 12.0
RIB_COUNT = 4
RIB_WIDTH = 8.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 6.0
RIB_ANGLE = 45.0
RIB_SPACING = 12.0
POCKET_DEPTH = 4.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DIST), BASE_THICKNESS)
s3d.pocket(base, s3d.circle(CENTRAL_HOLE_RADIUS * 2), depth=BASE_THICKNESS / 2, on=base.face("top"))
s3d.hole(base, HOLE_DIA, depth=HOLE_DEPTH, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))

def rib(y):
    piece = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=BASE_THICKNESS)
    return s3d.transform(piece, x=0, y=y, rz=RIB_ANGLE)

ribs = [rib(-BASE_WIDTH / 2 + RIB_SPACING / 2 + i * RIB_SPACING) for i in range(RIB_COUNT)]
s3d.join(base, ribs)
reinforcement = s3d.at(s3d.box("BottomReinforcement", BASE_LENGTH - 20, BASE_WIDTH - 20, POCKET_DEPTH), z=-POCKET_DEPTH)
s3d.join(base, reinforcement)
import sand3d as s3d

BASE_WIDTH = 80.0
BASE_DEPTH = 40.0
BASE_THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 60.0
WALL_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
CHAMFER_SIZE = 1.0
OUTER_FILLET = 2.0

base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=OUTER_FILLET), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=45)
s3d.pocket(base, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="cut", angle=45)
rib = s3d.at(s3d.extrude("Rib", s3d.rect(WALL_THICKNESS, RIB_HEIGHT), BASE_THICKNESS), x=-BASE_WIDTH / 2 + RIB_SPACING / 2, z=BASE_THICKNESS)
s3d.join(base, rib)
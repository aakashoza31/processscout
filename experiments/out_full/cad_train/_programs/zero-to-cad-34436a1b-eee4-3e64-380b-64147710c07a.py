import sand3d as s3d

OVERALL_WIDTH = 50.0
OVERALL_DEPTH = 50.0
BASE_THICKNESS = 5.0
TOP_THICKNESS = 5.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 60.0
POCKET_WIDTH = 8.0
POCKET_HEIGHT = 40.0
POCKET_DEPTH = 4.0
CHAMFER_SIZE = 1.0

base = s3d.extrude("base", s3d.rect(OVERALL_WIDTH, OVERALL_DEPTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=BASE_THICKNESS)
pocket_cutter = s3d.at(s3d.box("pocket cutter", POCKET_WIDTH, POCKET_DEPTH + 1.0, POCKET_HEIGHT), y=RIB_WIDTH / 2 - POCKET_DEPTH / 2 + 1.0 / 2, z=BASE_THICKNESS + RIB_HEIGHT / 2)
s3d.cut(rib, pocket_cutter)
top = s3d.at(s3d.extrude("top", s3d.rect(OVERALL_WIDTH, OVERALL_DEPTH, chamfer=CHAMFER_SIZE), TOP_THICKNESS), z=BASE_THICKNESS + RIB_HEIGHT)
s3d.join(base, rib, top)
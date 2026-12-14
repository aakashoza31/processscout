import sand3d as s3d
OVERALL_HEIGHT = 80.0
BASE_WIDTH = 40.0
TOP_WIDTH = 30.0
BASE_THICKNESS = 6.0
TOP_THICKNESS = 4.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 2.0
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 10.0
POCKET_DEPTH = 4.0
body = s3d.loft("SpacerBody", s3d.at(s3d.rect(BASE_WIDTH, BASE_THICKNESS), z=0), s3d.at(s3d.rect(TOP_WIDTH, TOP_THICKNESS), z=OVERALL_HEIGHT))
rib = s3d.box("SideRib", RIB_THICKNESS + 0.01, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=(BASE_WIDTH + TOP_WIDTH) / 4 + RIB_THICKNESS / 2 - 0.01 / 2, z=(OVERALL_HEIGHT - RIB_HEIGHT) / 2)
rib_pair = [rib, s3d.transform(s3d.copy(rib), mirror="x")]
s3d.join(body, rib_pair)
pocket_cutter = s3d.box("PocketCutter", POCKET_WIDTH, POCKET_DEPTH + 1.0, POCKET_HEIGHT)
pocket_cutter = s3d.at(pocket_cutter, y=BASE_THICKNESS / 2 - POCKET_DEPTH / 2 + 1.0 / 2, z=OVERALL_HEIGHT / 2 + OVERALL_HEIGHT * 0.4)
s3d.cut(body, pocket_cutter)
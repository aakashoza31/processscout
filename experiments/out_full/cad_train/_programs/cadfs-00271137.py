import sand3d as s3d

BASE_WIDTH = 50.8
BASE_HEIGHT = 50.8
EXTRUSION_DEPTH = 50.8
CUT_WIDTH = 25.4
CUT_HEIGHT = 25.4
CUT_DEPTH = 25.4

solid = s3d.box("SteppedSolid", BASE_WIDTH, BASE_HEIGHT, EXTRUSION_DEPTH)
cutter = s3d.at(s3d.box("CutoutTool", CUT_WIDTH, CUT_HEIGHT, CUT_DEPTH), x=BASE_WIDTH / 4, y=BASE_HEIGHT / 4, z=EXTRUSION_DEPTH / 2)
s3d.cut(solid, cutter)

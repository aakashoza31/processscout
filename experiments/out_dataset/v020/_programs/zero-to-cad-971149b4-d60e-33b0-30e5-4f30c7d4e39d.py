import sand3d as s3d

WIDTH = 40.0
DEPTH = 20.0
LOWER_THICKNESS = 6.0
TOP_PLATE_EXTRA = 10.0
TOP_HEIGHT = 12.0
CENTRAL_HOLE_DIA = 6.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 15.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 4.0
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 6.0
POCKET_DEPTH = 8.0

TOP_WIDTH = WIDTH - TOP_PLATE_EXTRA
TOP_DEPTH = DEPTH - TOP_PLATE_EXTRA
TOP_BOTTOM = LOWER_THICKNESS
TOP_TOP = LOWER_THICKNESS + TOP_HEIGHT

part = s3d.box("result", WIDTH, DEPTH, LOWER_THICKNESS)
top = s3d.box("top plate", TOP_WIDTH, TOP_DEPTH, TOP_HEIGHT)
s3d.at(top, z=TOP_BOTTOM)
s3d.chamfer(top, CHAMFER_SIZE, angle=45)
s3d.join(part, top)

rib = s3d.box("side rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH)
s3d.at(rib, y=DEPTH / 2, z=LOWER_THICKNESS / 2 - RIB_DEPTH / 2)
s3d.join(part, rib)

pocket_tool = s3d.box("pocket", POCKET_WIDTH, POCKET_DEPTH, POCKET_HEIGHT)
s3d.at(pocket_tool, x=-WIDTH / 4, y=-DEPTH / 2 + POCKET_DEPTH / 2, z=0)
s3d.cut(part, pocket_tool)

s3d.hole(part, CENTRAL_HOLE_DIA)
s3d.hole(part, MOUNT_HOLE_DIA, on=s3d.bbox(part, "+Y").move(z=TOP_HEIGHT / 2 - MOUNT_HOLE_SPACING / 2 + TOP_BOTTOM))
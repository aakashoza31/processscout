import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
TOP_LENGTH = 60.0
TOP_WIDTH = 35.0
HEIGHT = 60.0
WALL_THICKNESS = 1.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 5.0
CAVITY_MARGIN = 30.0
CAVITY_DEPTH = 10.0

outer = s3d.loft("outer shell", s3d.at(s3d.rect(BASE_LENGTH, BASE_WIDTH), z=0), s3d.at(s3d.rect(TOP_LENGTH, TOP_WIDTH), z=HEIGHT))
inner = s3d.loft("shell cavity", s3d.at(s3d.rect(BASE_LENGTH - 2 * WALL_THICKNESS, BASE_WIDTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS), s3d.at(s3d.rect(TOP_LENGTH - 2 * WALL_THICKNESS, TOP_WIDTH - 2 * WALL_THICKNESS), z=HEIGHT - WALL_THICKNESS))
outer = s3d.cut(outer, inner)
rib_x = s3d.at(s3d.box("longitudinal rib", RIB_THICKNESS, BASE_LENGTH - 2 * RIB_OFFSET, HEIGHT), z=0)
outer = s3d.join(outer, rib_x)
rib_y = s3d.at(s3d.box("cross rib", BASE_WIDTH - 2 * RIB_OFFSET, RIB_THICKNESS, HEIGHT), z=0)
outer = s3d.join(outer, rib_y)
cutter = s3d.at(s3d.box("top cavity cutter", CAVITY_MARGIN, CAVITY_MARGIN, CAVITY_DEPTH + WALL_THICKNESS), z=HEIGHT - CAVITY_DEPTH)
outer = s3d.cut(outer, cutter)
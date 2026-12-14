import sand3d as s3d

LENGTH = 80.0
BOTTOM_WIDTH = 50.0
BOTTOM_HEIGHT = 30.0
TOP_WIDTH = 40.0
TOP_HEIGHT = 20.0
WALL_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
HOLE_RADIUS = 5.0
CHAMFER_DIST = 2.0

outer = s3d.loft("OuterLoft", s3d.at(s3d.rect(BOTTOM_WIDTH, BOTTOM_HEIGHT), z=0), s3d.at(s3d.rect(TOP_WIDTH, TOP_HEIGHT), z=LENGTH))
inner = s3d.loft("InteriorCavity", s3d.at(s3d.rect(BOTTOM_WIDTH - 2 * WALL_THICKNESS, BOTTOM_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS), s3d.at(s3d.rect(TOP_WIDTH - 2 * WALL_THICKNESS, TOP_HEIGHT - 2 * WALL_THICKNESS), z=LENGTH + WALL_THICKNESS))
s3d.cut(outer, inner)
s3d.chamfer(outer, CHAMFER_DIST)
rib = s3d.box("CentralRib", RIB_WIDTH, RIB_HEIGHT, LENGTH)
s3d.join(outer, rib)
hole_tool = s3d.at(s3d.cylinder("hole tool", 2 * HOLE_RADIUS, BOTTOM_WIDTH + TOP_WIDTH), ry=90)
s3d.cut(outer, hole_tool)
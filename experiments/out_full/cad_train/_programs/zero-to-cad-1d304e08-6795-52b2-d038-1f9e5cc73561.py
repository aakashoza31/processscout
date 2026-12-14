import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
RIB_COUNT = 5
FILLET_RADIUS = 1.0
EDGE_CHAMFER = 0.5
HOLE_DIA = 4.0
HOLE_PATTERN_X = 2
HOLE_PATTERN_Y = 2
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
base = s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
pocket_tool = s3d.at(s3d.extrude("pocket_tool", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), PLATE_THICKNESS * 2), z=-PLATE_THICKNESS / 2)
s3d.cut(base, pocket_tool)
s3d.chamfer(base, EDGE_CHAMFER, edges="side", angle=45)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, PLATE_LENGTH), RIB_HEIGHT)
s3d.fillet(rib, FILLET_RADIUS)
ribs = s3d.at(rib, on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=PLATE_THICKNESS)
s3d.join(base, ribs)
import sand3d as s3d
RAIL_LENGTH = 100.0
RAIL_WIDTH = 50.0
RAIL_HEIGHT = 20.0
WALL_THICKNESS = 4.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 12.0
POCKET_OFFSET_Y = -RAIL_HEIGHT / 2 + WALL_THICKNESS + POCKET_DEPTH / 2
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 1.0
MOUNTING_HOLE_DIA = 5.0
MOUNTING_HOLE_SPACING = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 5.0
RIB_LENGTH = RAIL_WIDTH - 2 * WALL_THICKNESS
CUTTER_EXTRA = WALL_THICKNESS * 2
CUTTER_LENGTH = RAIL_LENGTH + CUTTER_EXTRA

rail = s3d.box("Rail", RAIL_WIDTH, RAIL_HEIGHT, RAIL_LENGTH)
pocket = s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_DEPTH, CUTTER_LENGTH)
pocket = s3d.at(pocket, y=POCKET_OFFSET_Y, z=(RAIL_LENGTH-CUTTER_LENGTH)/2)
s3d.cut(rail, pocket)
rib = s3d.box("Longitudinal rib", RIB_WIDTH, RIB_HEIGHT, RAIL_LENGTH)
rib = s3d.at(rib, y=RAIL_HEIGHT/2-RIB_HEIGHT/2)
s3d.join(rail, rib)
hole_tool = s3d.cylinder("Mounting hole cutter", MOUNTING_HOLE_DIA, RAIL_WIDTH + CUTTER_EXTRA)
hole_tool = s3d.at(hole_tool, ry=90, x=-(RAIL_WIDTH+CUTTER_EXTRA)/2, z=RAIL_LENGTH/2-MOUNTING_HOLE_SPACING/2)
hole_tool2 = s3d.copy(hole_tool)
hole_tool2 = s3d.at(hole_tool2, z=MOUNTING_HOLE_SPACING)
s3d.cut(rail, hole_tool)
s3d.cut(rail, hole_tool2)
s3d.fillet(rail, FILLET_RADIUS, edges="side")
s3d.chamfer(rail, CHAMFER_SIZE, edges="top bottom")
top_rib = s3d.box("Top rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT)
top_rib = s3d.at(top_rib, z=RAIL_LENGTH)
s3d.join(rail, top_rib)
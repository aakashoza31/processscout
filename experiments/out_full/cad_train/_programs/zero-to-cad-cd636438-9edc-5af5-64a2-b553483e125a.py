import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 50
PLATE_THICKNESS = 5
SLOT_LENGTH = 40
SLOT_WIDTH = 6
FILLET_RADIUS = 2
EDGE_CHAMFER = 0.5
HOLE_DIAMETER = 6
HOLE_SPACING = 20
HOLE_ROWS = 2
HOLE_COLUMNS = 2
RIB_HEIGHT = 3
RIB_THICKNESS = 2
RIB_SPACING = 15

plate = s3d.extrude("Reinforcement Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_CHAMFER, edges="side", angle=45)
slot_tool = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * EDGE_CHAMFER)
slot_tool = s3d.at(slot_tool, z=-EDGE_CHAMFER)
s3d.cut(plate, slot_tool)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))
rib = s3d.extrude("Central Reinforcing Rib", s3d.rect(RIB_THICKNESS, RIB_SPACING), RIB_HEIGHT)
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(plate, rib)
s3d.chamfer(plate, EDGE_CHAMFER, edges="all")
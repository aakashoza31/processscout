import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 12.0
CENTRAL_HOLE_DIAMETER = 20.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_LENGTH = 10.0
VENT_SLOT_COUNT = 12
VENT_SLOT_RADIUS = 30.0
CORNER_HOLE_DIAMETER = 6.0
CORNER_HOLE_OFFSET = 10.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5

plate = s3d.extrude("Base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
s3d.hole(plate, CORNER_HOLE_DIAMETER, on=s3d.grid(2, 2, BLOCK_LENGTH - 2 * CORNER_HOLE_OFFSET, BLOCK_WIDTH - 2 * CORNER_HOLE_OFFSET))
vent_tool = s3d.box("Vent cutter", VENT_SLOT_WIDTH, VENT_SLOT_LENGTH, BLOCK_THICKNESS + RIB_HEIGHT + 2 * CHAMFER_SIZE)
vent_tool = s3d.at(vent_tool, z=(BLOCK_THICKNESS + RIB_HEIGHT + 2 * CHAMFER_SIZE) / 2)
vents = s3d.at(vent_tool, on=s3d.ring(VENT_SLOT_COUNT, VENT_SLOT_RADIUS))
s3d.cut(plate, vents)
rib = s3d.box("Bottom rib", RIB_WIDTH, BLOCK_LENGTH, RIB_HEIGHT)
rib = s3d.at(rib, z=-RIB_HEIGHT)
s3d.join(plate, rib)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top", angle=30)

import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_HEIGHT = 30.0
THICKNESS = 5.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 5.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 12.0
SLOT_OFFSET = 15.0
CHAMFER = 1.0
RIB_CHAMFER = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), THICKNESS)
s3d.chamfer(plate, CHAMFER)
slot_tool = s3d.extrude("Slot tool", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), THICKNESS + 2 * CHAMFER)
slot_tools = s3d.at(slot_tool, on=s3d.grid(2, 1, PLATE_WIDTH - 2 * SLOT_OFFSET), z=-CHAMFER)
s3d.cut(plate, slot_tools)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT, taper=RIB_CHAMFER / RIB_HEIGHT)
rib = s3d.at(rib, z=THICKNESS)
s3d.join(plate, rib)
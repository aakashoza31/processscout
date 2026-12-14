import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
ISLAND_LENGTH = 40.0
ISLAND_WIDTH = 30.0
ISLAND_HEIGHT = 4.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
SLOT_OFFSET = 25.0
SLOT_EDGE_FILLET = 1.5
TOP_CHAMFER = 0.5

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH + PLATE_THICKNESS, SLOT_WIDTH + PLATE_THICKNESS), PLATE_THICKNESS * 3, both=True)
slot_tool = s3d.at(slot_tool, x=-SLOT_OFFSET)
slot_other = s3d.at(s3d.copy(slot_tool), x=SLOT_OFFSET)
s3d.cut(plate, slot_tool, slot_other)
s3d.fillet(plate, SLOT_EDGE_FILLET, edges="top")
island = s3d.box("island", ISLAND_LENGTH, ISLAND_WIDTH, ISLAND_HEIGHT)
island = s3d.at(island, z=PLATE_THICKNESS)
s3d.chamfer(island, TOP_CHAMFER, edges="top")
s3d.join(plate, island)

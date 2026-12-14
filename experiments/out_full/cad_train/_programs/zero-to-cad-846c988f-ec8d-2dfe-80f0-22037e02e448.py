import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
CORNER_FILLET = 6.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 14.0
HOLE_DIAMETER = 6.0
EDGE_MARGIN = 12.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0
CHAMFER_DISTANCE = 2.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_FILLET), PLATE_THICKNESS)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)
slot_center_x = PLATE_LENGTH / 2 - EDGE_MARGIN - SLOT_LENGTH / 2
slot = s3d.box("Slot tool", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS)
s3d.cut(plate, s3d.at(slot, x=slot_center_x, z=BOSS_HEIGHT - PLATE_THICKNESS), s3d.at(s3d.copy(slot), x=-slot_center_x, z=BOSS_HEIGHT - PLATE_THICKNESS))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")
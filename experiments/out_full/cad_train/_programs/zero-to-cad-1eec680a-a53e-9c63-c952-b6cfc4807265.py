import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 4.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 10.0
CHAMFER_SIZE = 2.0
EDGE_FILLET_RADIUS = 1.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=EDGE_FILLET_RADIUS), PLATE_THICKNESS)
slot_x = PLATE_LENGTH / 2 - SLOT_OFFSET - SLOT_WIDTH / 2
slot_y = PLATE_WIDTH / 2 - SLOT_OFFSET - SLOT_WIDTH / 2
s3d.cut(plate,
    s3d.at(s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * CHAMFER_SIZE), x=slot_x, z=-CHAMFER_SIZE),
    s3d.at(s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * CHAMFER_SIZE), x=-slot_x, z=-CHAMFER_SIZE),
    s3d.at(s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * CHAMFER_SIZE), y=slot_y, rz=90, z=-CHAMFER_SIZE),
    s3d.at(s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * CHAMFER_SIZE), y=-slot_y, rz=90, z=-CHAMFER_SIZE))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top", angle=45)
s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top", angle=45)
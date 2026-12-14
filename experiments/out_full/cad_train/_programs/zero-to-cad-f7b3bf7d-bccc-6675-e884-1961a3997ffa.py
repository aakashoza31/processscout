import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 12.0
CENTRAL_BORE_DIAMETER = 20.0
SHAFT_BOSS_DIAMETER = 30.0
SHAFT_BOSS_HEIGHT = 8.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
SLOT_OFFSET_FROM_EDGE = 12.0
MOUNT_HOLE_DIAMETER = 5.0
CBORE_OUTER = 5.0
CBORE_DEPTH = 3.0
EDGE_FILLET_RADIUS = 3.0
TOP_CHAMFER = 0.8

slot_center_x = PLATE_LENGTH / 2 - SLOT_OFFSET_FROM_EDGE
slot_center_y = PLATE_WIDTH / 2 - SLOT_OFFSET_FROM_EDGE
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=EDGE_FILLET_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_BORE_DIAMETER)
boss = s3d.at(s3d.cylinder("shaft boss", SHAFT_BOSS_DIAMETER, SHAFT_BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
slot_x = s3d.extrude("slot x cutters", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 2)
slot_x = s3d.at(slot_x, z=-PLATE_THICKNESS / 2, on=s3d.grid(2, 1, slot_center_x * 2))
slot_y = s3d.extrude("slot y cutters", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 2)
slot_y = s3d.at(slot_y, z=-PLATE_THICKNESS / 2, rz=90, on=s3d.grid(1, 2, 0, slot_center_y * 2))
s3d.cut(plate, slot_x, slot_y)
s3d.chamfer(plate, TOP_CHAMFER, edges="top", angle=30)

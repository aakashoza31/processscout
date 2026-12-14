import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 100.0
PLATE_THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 20.0
SLOT_OFFSET_Y = 15.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 20.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 6.0
HOLE_OFFSET_RADIUS = 30.0

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
slot_y = PLATE_WIDTH / 2 - SLOT_OFFSET_Y
slot_cutters = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_HEIGHT, PLATE_THICKNESS * 2), on=s3d.grid(1, 2, 0, 2 * slot_y))
s3d.cut(plate, slot_cutters)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 2, 2 * RIB_OFFSET, 2 * RIB_OFFSET), z=-RIB_HEIGHT / 2)
s3d.join(plate, ribs)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.chamfer(plate, CHAMFER_DIST, edges="side")
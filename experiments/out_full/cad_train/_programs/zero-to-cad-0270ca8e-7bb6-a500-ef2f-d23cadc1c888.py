import sand3d as s3d

OVERALL_WIDTH = 70
OVERALL_HEIGHT = 30
BASE_THICKNESS = 5
WALL_THICKNESS = 2
BOSS_DIAMETER = 12
BOSS_HEIGHT = 3
SIDE_FILLET_RADIUS = 2
SLOT_WIDTH = 4
SLOT_LENGTH = 20
SLOT_OFFSET_Y = 8
MOUNT_HOLE_DIAMETER = 3
MOUNT_HOLE_SPACING = 20
CHAMFER_SIZE = 0.5

plate = s3d.extrude("Plate", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT), BASE_THICKNESS)
s3d.fillet(plate, SIDE_FILLET_RADIUS, edges="side")
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=-BOSS_HEIGHT)
s3d.join(plate, boss)
slot_depth = BASE_THICKNESS + BOSS_HEIGHT
slot = s3d.at(s3d.box("Slot cutter", slot_depth, SLOT_WIDTH, SLOT_LENGTH), x=OVERALL_WIDTH / 2 - slot_depth / 2, z=BASE_THICKNESS / 2 + SLOT_OFFSET_Y - SLOT_LENGTH / 2)
s3d.cut(plate, slot)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, depth=slot_depth + 2, on=s3d.grid(3, 1, MOUNT_HOLE_SPACING / 2))
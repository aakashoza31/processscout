import sand3d as s3d

PLATE_LENGTH = 90.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 15.0
BOLT_CIRCLE_RADIUS = 30.0
BOLT_HOLE_DIA = 5.0
CHAMFER_DIST = 2.0
MOUNT_HOLE_DIA = 8.0
MOUNT_HOLE_SPACING = 70.0
RIB_WIDTH = 6.0
RIB_LENGTH = 40.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 15.0
POCKET_DEPTH = 4.0
TOP_SLOT_WIDTH = 6.0
TOP_SLOT_DEPTH = 5.0

plate = s3d.box("parametric_part", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
boss_lower = s3d.cylinder("boss_lower", 2 * BOSS_RADIUS, BOSS_HEIGHT - CHAMFER_DIST)
boss_top = s3d.at(s3d.cone("boss_top", 2 * BOSS_RADIUS, CHAMFER_DIST, d2=2 * (BOSS_RADIUS - CHAMFER_DIST)), z=BOSS_HEIGHT - CHAMFER_DIST)
s3d.join(plate, boss_lower, boss_top)
s3d.hole(plate, BOLT_HOLE_DIA, on=s3d.ring(5, BOLT_CIRCLE_RADIUS))
pocket = s3d.at(s3d.extrude("pocket_tool", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), POCKET_DEPTH), y=-PLATE_WIDTH / 4, z=BOSS_HEIGHT - POCKET_DEPTH)
s3d.cut(plate, pocket)
slot = s3d.at(s3d.box("slot_tool", TOP_SLOT_WIDTH, TOP_SLOT_DEPTH, TOP_SLOT_DEPTH), x=BOSS_RADIUS / 2, z=BOSS_HEIGHT - TOP_SLOT_DEPTH)
s3d.cut(plate, slot)
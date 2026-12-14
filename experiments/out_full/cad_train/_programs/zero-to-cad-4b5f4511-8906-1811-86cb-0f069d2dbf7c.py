import sand3d as s3d

FLANGE_WIDTH = 80.0
FLANGE_HEIGHT = 60.0
FLANGE_THICKNESS = 8.0
CORNER_RADIUS = 6.0
MOUNT_HOLE_DIA = 5.0
MOUNT_SPACING_X = 60.0
MOUNT_SPACING_Y = 40.0
CHAMFER_SIZE = 1.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
COUNTERSINK_DIA = 9.0
COUNTERSINK_DEPTH = 2.0
OVAL_SLOT_WIDTH = 40.0
OVAL_SLOT_HEIGHT = 15.0
SLOT_CENTER_Y = -10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 5.0
RIB_SPACING = 20.0

plate = s3d.extrude("Parametric flange", s3d.rect(FLANGE_WIDTH, FLANGE_HEIGHT, r=CORNER_RADIUS), FLANGE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_SPACING_X, MOUNT_SPACING_Y), csk=(COUNTERSINK_DIA, 90))
boss = s3d.cylinder("Central boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.join(plate, boss)
rib_length = FLANGE_WIDTH - 2 * CORNER_RADIUS
rib_y = FLANGE_HEIGHT / 2 - RIB_THICKNESS / 2
ribs = s3d.at(s3d.box("Side rib", rib_length, RIB_THICKNESS, RIB_HEIGHT), on=[s3d.Frame((0, rib_y, 0)), s3d.Frame((0, -rib_y, 0))])
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_SIZE, angle=45)
slot = s3d.extrude("Slot", s3d.slot(OVAL_SLOT_WIDTH, OVAL_SLOT_HEIGHT), FLANGE_THICKNESS + BOSS_HEIGHT + 2 * CHAMFER_SIZE)
slot = s3d.at(slot, y=SLOT_CENTER_Y, z=-CHAMFER_SIZE)
s3d.cut(plate, slot)
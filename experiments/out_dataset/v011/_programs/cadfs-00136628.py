import sand3d as s3d

PLATE_THICKNESS = 1.5
OUTER_X = 19.0
OUTER_Y = 10.0
ARM_X = 11.5
ARM_END_X = 12.0
ARM_END_Y = 18.0
CORNER_RADIUS = 0.5
HOLE_RADIUS = 1.6
HOLE_X_LEFT = -15.23
HOLE_X_RIGHT = 14.77
HOLE_Y = 15.0
BOSS_X0 = -19.0
BOSS_X1 = -14.0
BOSS_Y0 = 0.0
BOSS_Y1 = 8.0
BOSS_HEIGHT = 4.0
SLOT_X0 = -7.6
SLOT_X1 = -0.4
SLOT_Y0 = 0.95
SLOT_Y1 = 4.55
SLOT_DEPTH = 4.8

outline = [(-ARM_X, -ARM_END_Y), (ARM_X, -ARM_END_Y), (ARM_X, -OUTER_Y), (OUTER_X, -OUTER_Y), (OUTER_X, OUTER_Y), (ARM_X, OUTER_Y), (ARM_X, ARM_END_Y), (-ARM_X, ARM_END_Y), (-ARM_X, OUTER_Y), (-OUTER_X, OUTER_Y), (-OUTER_X, -OUTER_Y), (-ARM_X, -OUTER_Y)]
plate = s3d.extrude("Plate", s3d.poly(outline, fillet=CORNER_RADIUS), PLATE_THICKNESS, both=True)
slot = s3d.box("slot cutter", SLOT_X1 - SLOT_X0, SLOT_Y1 - SLOT_Y0, PLATE_THICKNESS + 2.0)
slot = s3d.at(slot, x=(SLOT_X0 + SLOT_X1) / 2, y=(SLOT_Y0 + SLOT_Y1) / 2, z=-1.0)
s3d.cut(plate, slot)
boss = s3d.box("boss", BOSS_X1 - BOSS_X0, BOSS_Y1 - BOSS_Y0, BOSS_HEIGHT)
boss = s3d.at(boss, x=(BOSS_X0 + BOSS_X1) / 2, y=(BOSS_Y0 + BOSS_Y1) / 2, z=PLATE_THICKNESS / 2)
s3d.join(plate, boss)
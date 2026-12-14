import sand3d as s3d
WIDTH = 70.0
DEPTH = 30.0
THICKNESS = 8.0
FILLET_RADIUS = 2.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
BOSS_EXTRA = 2.0
HOLE_DIAMETER = 6.0
CBORE_DIAMETER = 10.0
CBORE_DEPTH = 4.0
plate = s3d.extrude("base", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), THICKNESS)
slots = s3d.at(s3d.extrude("slot_cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), 3 * THICKNESS), x=WIDTH / 4, z=-THICKNESS)
other_slot = s3d.transform(s3d.copy(slots), mirror="x")
s3d.cut(plate, slots, other_slot)
boss = s3d.at(s3d.cylinder("boss", 2 * (12.0), BOSS_EXTRA), z=THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH))
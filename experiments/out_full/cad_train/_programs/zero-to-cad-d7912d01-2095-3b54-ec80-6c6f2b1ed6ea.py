import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_DEPTH = 30.0
PLATE_THICKNESS = 5.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 8.0
OUTER_CHAMFER = 2.0
MOUNTING_HOLE_DIAMETER = 3.0
MOUNTING_HOLE_OFFSET = 20.0
SLOT_WIDTH = 5.0
SLOT_HEIGHT = 12.0
SLOT_DEPTH = 2.5

plate = s3d.extrude("base", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=OUTER_CHAMFER), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
plate = s3d.join(plate, boss)
plate = s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=[(-MOUNTING_HOLE_OFFSET, 0), (MOUNTING_HOLE_OFFSET, 0)])
slot = s3d.at(s3d.box("side slot cutter", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH + PLATE_THICKNESS), z=PLATE_THICKNESS / 2)
slot_copies = s3d.at(slot, on=s3d.grid(1, 2, 0, PLATE_DEPTH - SLOT_HEIGHT))
s3d.delete(slot)
plate = s3d.cut(plate, slot_copies)
import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_DEPTH = 40.0
PLATE_THICKNESS = 5.0
FILLET_RADIUS = 0.8
SLOT_WIDTH = 20.0
SLOT_DEPTH = 5.0
HOLE_OFFSET = 25.0
HOLE_DIAMETER = 4.0
HOLE_DEPTH = 3.5
BOSS_DIAMETER = 22.0
BOSS_HEIGHT = 8.0
BOSS_CHAMFER = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.pocket(plate, s3d.rect(SLOT_WIDTH, SLOT_DEPTH), depth=PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)], depth=HOLE_DEPTH)
boss = s3d.extrude("Boss", s3d.polygon(6, BOSS_DIAMETER), BOSS_HEIGHT)
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.chamfer(boss, BOSS_CHAMFER, edges="top")
s3d.join(plate, boss)
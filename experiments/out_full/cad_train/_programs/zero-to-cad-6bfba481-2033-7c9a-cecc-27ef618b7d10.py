import sand3d as s3d
OUTER_RADIUS = 45.0
THICKNESS = 8.0
SPLIT_GAP_WIDTH = 6.0
CLEARANCE_HOLE_DIAMETER = 6.0
CLEARANCE_HOLE_OFFSET = 20.0
FILLET_RADIUS = 1.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 4.0

plate = s3d.extrude("base", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
slot = s3d.extrude("split_slot", s3d.rect(SPLIT_GAP_WIDTH, OUTER_RADIUS), THICKNESS + THICKNESS / 2)
slot = s3d.at(slot, x=OUTER_RADIUS / 2, z=-THICKNESS / 4)
s3d.cut(plate, slot)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=(CLEARANCE_HOLE_OFFSET, 0))
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=THICKNESS)
s3d.join(plate, boss)
s3d.fillet(plate, FILLET_RADIUS, edges="cut")
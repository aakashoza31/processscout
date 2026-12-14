import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 22.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 0.5
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0

plate = s3d.extrude("result", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST, angle=45)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=[(HOLE_OFFSET, 0), (-HOLE_OFFSET, 0)])
slot = s3d.extrude("slot_tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS + 2 * (CHAMFER_DIST + 1.0))
slot = s3d.at(slot, y=-PLATE_WIDTH / 2 + SLOT_WIDTH / 2, z=-(CHAMFER_DIST + 1.0))
s3d.cut(plate, slot)
import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 10.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
RIB_HEIGHT = 1.5
RIB_OFFSET = 5.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 3.0
CHAMFER_SIZE = 0.5

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * HOLE_OFFSET, PLATE_WIDTH - 2 * HOLE_OFFSET))
slot = s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * CHAMFER_SIZE)
s3d.cut(base, s3d.at(slot, z=-CHAMFER_SIZE))
rib = s3d.extrude("rib", s3d.rect(PLATE_LENGTH - 2 * RIB_OFFSET, PLATE_WIDTH - 2 * RIB_OFFSET), RIB_HEIGHT, taper=45, on=base.face("top"))
s3d.join(base, rib)
boss = s3d.cone("recessed_boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
s3d.cut(base, s3d.at(boss, z=PLATE_THICKNESS - BOSS_HEIGHT))
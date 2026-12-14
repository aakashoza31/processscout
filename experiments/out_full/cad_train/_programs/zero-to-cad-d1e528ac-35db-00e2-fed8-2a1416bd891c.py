import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
CHAMFER_SIZE = 2.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
PIN_HOLE_DIAMETER = 6.0
HOLE_DIAMETER = 5.5
HOLE_SPACING = 30.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_OFFSET = 10.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
BOSS_FILLET_RADIUS = 1.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE)
boss = s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.fillet(boss, BOSS_FILLET_RADIUS)
s3d.join(plate, boss)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, PLATE_WIDTH - 2 * RIB_OFFSET, RIB_HEIGHT), on=s3d.grid(2, 1, 2 * RIB_OFFSET), z=-RIB_HEIGHT)
s3d.join(plate, ribs)
s3d.hole(plate, PIN_HOLE_DIAMETER)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING))
slot = s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS)
slot = s3d.at(slot, z=PLATE_THICKNESS)
s3d.cut(plate, slot)
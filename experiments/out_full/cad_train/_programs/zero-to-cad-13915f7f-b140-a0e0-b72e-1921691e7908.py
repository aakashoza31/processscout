import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
WALL_THICKNESS = 4.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 10.0
SLOT_LENGTH = 10.0
SLOT_WIDTH = 4.0
SLOT_SPACING = 12.0
NUM_SLOTS = 6
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 8.0
CHAMFER_SIZE = 0.8

assembly = s3d.extrude("assembly", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), WALL_THICKNESS)
s3d.chamfer(assembly, CHAMFER_SIZE)
s3d.hole(assembly, HOLE_DIAMETER, on=(HOLE_OFFSET, HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=WALL_THICKNESS)
s3d.chamfer(boss, CHAMFER_SIZE)
s3d.join(assembly, boss)
slots = s3d.at(s3d.box("slot", SLOT_LENGTH, WALL_THICKNESS + WALL_THICKNESS / 2, SLOT_WIDTH), on=s3d.grid(3, 1, SLOT_SPACING).move(x=SLOT_SPACING, y=PLATE_WIDTH / 2 - WALL_THICKNESS / 2), z=-WALL_THICKNESS / 2)
s3d.cut(assembly, slots)
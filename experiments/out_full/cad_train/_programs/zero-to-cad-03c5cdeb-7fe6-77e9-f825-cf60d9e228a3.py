import sand3d as s3d
LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 5.0
OUTER_RADIUS = 4.0
SLOT_LENGTH = 15.0
SLOT_WIDTH = 10.0
SLOT_DEPTH = 3.0
SLOT_FILLET = 4.0
SLOT_SPACING = 20.0
NUM_SLOTS = 3
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_Y = 5.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_LENGTH = LENGTH - 20.0
CHAMFER_SIZE = 0.5

base = s3d.extrude("base", s3d.rect(LENGTH, WIDTH, r=OUTER_RADIUS), THICKNESS)
slots = s3d.extrude("slots", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=SLOT_FILLET), SLOT_DEPTH + THICKNESS + BOSS_HEIGHT + RIB_HEIGHT)
slots = s3d.at(slots, x=0, y=0, z=THICKNESS-SLOT_DEPTH)
s3d.cut(base, s3d.at(slots, on=s3d.grid(NUM_SLOTS, 1, SLOT_SPACING)))
boss = s3d.at(s3d.cylinder("central boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=[(-LENGTH/2+10, WIDTH/2-HOLE_OFFSET_Y), (LENGTH/2-10, WIDTH/2-HOLE_OFFSET_Y)])
rib = s3d.at(s3d.box("underside rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(base, rib)
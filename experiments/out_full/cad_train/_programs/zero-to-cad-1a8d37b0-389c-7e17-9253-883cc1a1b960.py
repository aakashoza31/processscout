import sand3d as s3d

BLOCK_LENGTH = 60.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 20.0
CORNER_FILLET = 5.0
HOLE_DIAMETER = 10.0
HOLE_DEPTH = 15.0
HOLE_OFFSET = 12.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 40.0
BOSS_DIAMETER = 14.0
BOSS_HEIGHT = 8.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 8.0
RIB_LENGTH = 30.0
RIB_SPACING = 15.0
FILLET_RADIUS = 1.0

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=CORNER_FILLET), BLOCK_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((-BLOCK_LENGTH / 2 + HOLE_OFFSET, -BLOCK_WIDTH / 2 + HOLE_OFFSET, BLOCK_THICKNESS)))
slot_face = s3d.Frame((0, BLOCK_WIDTH / 2, BLOCK_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(base, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=BLOCK_THICKNESS + 2.0, on=slot_face)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=-BLOCK_LENGTH / 2, y=0, z=BLOCK_THICKNESS / 2, ry=90)
s3d.join(base, boss)

def rib(x, y):
    piece = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_LENGTH), x=x, y=y, z=BLOCK_THICKNESS / 2)
    s3d.hole(piece, RIB_WIDTH / 2, depth=RIB_LENGTH + 1, on=s3d.Frame((x, y, BLOCK_THICKNESS / 2 + RIB_LENGTH)))
    return piece

ribs = [rib(CORNER_FILLET + RIB_WIDTH / 2, CORNER_FILLET + RIB_THICKNESS / 2), rib(CORNER_FILLET + RIB_WIDTH / 2, CORNER_FILLET + RIB_SPACING + RIB_THICKNESS / 2)]
s3d.join(base, ribs)
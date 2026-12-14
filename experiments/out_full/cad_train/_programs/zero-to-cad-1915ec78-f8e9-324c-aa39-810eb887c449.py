import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 50.0
BRACKET_THICKNESS = 6.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 12.0
HOLE_CLEARANCE = 4.2
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 3.0
HOLE_SPACING = 30.0
RIB_DEPTH = 4.0
RIB_HEIGHT = 8.0
RIB_SPAN = BRACKET_WIDTH - 2 * 8.0
CHAMFER_SIZE = 1.0

base = s3d.at(s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, chamfer=CHAMFER_SIZE), BRACKET_THICKNESS), z=1)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=7)
s3d.join(base, boss)
rib = s3d.box("Rib", RIB_SPAN, RIB_DEPTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.grid(2, 1, BRACKET_LENGTH + RIB_SPAN))
ribs = s3d.at(ribs, z=0)
s3d.join(base, ribs)
s3d.hole(base, HOLE_CLEARANCE, on=(0, 0), cbore=(CBORE_DIAMETER, CBORE_DEPTH))
s3d.hole(base, HOLE_CLEARANCE, on=s3d.grid(2, 1, HOLE_SPACING))
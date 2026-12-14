import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 50.0
BRACKET_THICKNESS = 6.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
HOLE_CLEARANCE = 7.0
CBORE_DIAMETER = 10.0
CBORE_DEPTH = 3.0
CHAMFER_DIST = 2.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 8.0
RIB_OFFSET = 10.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0

base = s3d.box("Base", BRACKET_WIDTH, BRACKET_LENGTH, BRACKET_THICKNESS)
base = s3d.at(base, x=-27.5, z=1.0)
s3d.chamfer(base, CHAMFER_DIST)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=-27.5, z=1.0)
s3d.join(base, boss)
ribs = s3d.at(s3d.box("Ribs", BRACKET_LENGTH, RIB_THICKNESS, RIB_HEIGHT), x=12.5)
ribs2 = s3d.at(s3d.copy(ribs), y=BRACKET_WIDTH / 2 - RIB_OFFSET)
ribs1 = s3d.at(ribs, y=-BRACKET_WIDTH / 2 + RIB_OFFSET)
s3d.join(base, ribs1, ribs2)
s3d.hole(base, HOLE_CLEARANCE, on=s3d.grid(2, 3, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-27.5, y=HOLE_SPACING_Y / 2))
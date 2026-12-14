import sand3d as s3d

BRACKET_WIDTH = 60.0
BRACKET_HEIGHT = 40.0
BRACKET_THICKNESS = 8.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 15.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
FILLET_RADIUS = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 10.0
RIB_OFFSET = 5.0

base = s3d.at(s3d.extrude("Base", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT, r=FILLET_RADIUS), BRACKET_THICKNESS), z=BRACKET_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 3, 2 * HOLE_SPACING_X, HOLE_SPACING_Y))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=2 * BRACKET_THICKNESS)
s3d.join(base, boss)
rib_x = BRACKET_WIDTH / 2 - RIB_OFFSET - RIB_WIDTH / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), x=rib_x, y=-RIB_WIDTH / 2, z=0)
other_rib = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(base, rib, other_rib)
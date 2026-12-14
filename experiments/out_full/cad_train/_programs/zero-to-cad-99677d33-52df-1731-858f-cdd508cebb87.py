import sand3d as s3d

BRACKET_WIDTH = 70.0
BRACKET_HEIGHT = 40.0
BRACKET_THICKNESS = 8.0
CORNER_FILLET = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 5.0
BLIND_HOLE_DEPTH = 5.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
RIB_OFFSET = 10.0

plate = s3d.extrude("BracketBase", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT, r=CORNER_FILLET), BRACKET_THICKNESS)
boss = s3d.at(s3d.cylinder("CentralBoss", BOSS_DIAMETER, BOSS_HEIGHT), z=BRACKET_THICKNESS)
s3d.join(plate, boss)

rib_length = RIB_OFFSET + CORNER_FILLET / 8
negative_rib = s3d.at(s3d.box("NegativeSideRib", RIB_THICKNESS, rib_length, RIB_HEIGHT), y=-BRACKET_HEIGHT / 2 - RIB_OFFSET / 2 + CORNER_FILLET / 16, z=BRACKET_THICKNESS / 2 - RIB_HEIGHT / 2)
positive_rib = s3d.at(s3d.box("PositiveSideRib", RIB_THICKNESS, rib_length, RIB_HEIGHT), y=BRACKET_HEIGHT / 2 + RIB_OFFSET / 2 - CORNER_FILLET / 16, z=BRACKET_THICKNESS / 2 - RIB_HEIGHT / 2)
s3d.join(plate, negative_rib, positive_rib)
s3d.hole(plate, HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.grid(2, 2, BRACKET_WIDTH / 2, BRACKET_HEIGHT / 2))
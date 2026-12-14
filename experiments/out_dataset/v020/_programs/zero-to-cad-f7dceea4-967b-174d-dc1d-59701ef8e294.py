import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 6.0
BOSS_LENGTH = 30.0
BOSS_WIDTH = 20.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 5.0
EDGE_FILLET_RADIUS = 2.0
RIB_RADIUS = 2.0
RIB_HEIGHT = 8.0
RIB_OFFSET_X = 20.0
HOLE_OFFSET_X = 15.0
HOLE_OFFSET_Y = 10.0

plate = s3d.extrude("bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH), BRACKET_THICKNESS)
boss = s3d.extrude("boss", s3d.rect(BOSS_LENGTH, BOSS_WIDTH), BOSS_HEIGHT)
s3d.join(plate, boss)
ribs = s3d.at(s3d.cylinder("rib", RIB_RADIUS * 2, RIB_HEIGHT), on=s3d.grid(2, 1, 2 * RIB_OFFSET_X))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=[s3d.Frame((0, 0, 0)), *s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y)])
s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="top")
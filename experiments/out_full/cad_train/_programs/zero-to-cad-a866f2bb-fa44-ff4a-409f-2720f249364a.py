import sand3d as s3d

LEG_LENGTH_X = 70.0
LEG_LENGTH_Y = 50.0
LEG_WIDTH = 20.0
THICKNESS = 8.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 12.0
CHAMFER_DIST = 1.0
HOLE_DIAMETER = 5.0
HOLE_MARGIN = 10.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 4.0

bracket = s3d.extrude("Bracket", s3d.poly([(-40, -30), (30, -30), (30, -20), (40, -20), (40, 30), (20, 30), (20, -10), (-40, -10)], chamfer=CHAMFER_DIST), THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=30, y=-20, z=THICKNESS / 2)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=30, y=-20, z=THICKNESS / 2)
s3d.join(bracket, boss, rib)
s3d.hole(bracket, HOLE_DIAMETER, on=[(-22.5, -20), (12.5, -20), (30, -7.5), (30, 17.5)])
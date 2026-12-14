import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
FLANGE_WIDTH = 20.0
FLANGE_HEIGHT = 30.0
BOSS_DIAMETER = 20.0
BOSS_DEPTH = 4.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 5.0
HOLE_OFFSET = 12.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 20.0
RIB_DEPTH = 3.0
RIB_SPACING = 15.0
CHAMFER_DISTANCE = 1.0

bracket = s3d.extrude("Bracket", s3d.poly([(-40.0, -35.0), (40.0, -35.0), (40.0, 5.0), (20.0, 5.0), (20.0, 35.0), (-40.0, 35.0)]), BASE_THICKNESS)
boss_cutter = s3d.at(s3d.cylinder("BossCutter", BOSS_DIAMETER * 2, BOSS_DEPTH), x=30.0, y=20.0)
s3d.cut(bracket, boss_cutter)
s3d.hole(bracket, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(-28.0, -23.0), (28.0, -23.0), (-28.0, 23.0), (8.0, 23.0)])
s3d.pocket(bracket, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH, on=[s3d.Frame((27.0, 0.0, 8.0)), s3d.Frame((27.0, 15.0, 8.0))])
s3d.chamfer(bracket, CHAMFER_DISTANCE, edges="top")
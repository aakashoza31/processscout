import sand3d as s3d

DISC_DIAMETER = 80.0
DISC_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_RADIUS = 20.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.4
RIB_WIDTH = 6.0
RIB_DEPTH = 3.0
POCKET_OFFSET = DISC_DIAMETER / 4.0
POCKET_LENGTH = DISC_DIAMETER / 2.0

part = s3d.cylinder("Part", DISC_DIAMETER, DISC_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=DISC_THICKNESS)
s3d.join(part, boss)
s3d.hole(part, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET_RADIUS))
pocket_tool = s3d.extrude("pocket", s3d.rect(RIB_WIDTH, POCKET_LENGTH), RIB_DEPTH)
pockets = s3d.at(pocket_tool, on=[s3d.Frame((-POCKET_OFFSET, 0, DISC_THICKNESS - RIB_DEPTH)), s3d.Frame((POCKET_OFFSET, 0, DISC_THICKNESS - RIB_DEPTH))])
s3d.cut(part, pockets)
s3d.fillet(part, FILLET_RADIUS, edges="pocket.side")
s3d.chamfer(part, CHAMFER_DISTANCE, edges="Boss.top")
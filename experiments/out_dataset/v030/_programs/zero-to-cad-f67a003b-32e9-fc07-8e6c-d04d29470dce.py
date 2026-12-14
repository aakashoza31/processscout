import sand3d as s3d

LEG_HEIGHT = 60.0
FOOT_LENGTH = 40.0
LEG_WIDTH = 20.0
FOOT_WIDTH = 30.0
THICKNESS = 5.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 5.0
EDGE_CLEARANCE = 5.0
CHAMFER_DISTANCE = 2.0

outline = [(-25, -30), (-25, 30), (-5, 30), (-5, -10), (25, -10), (25, -30)]
base = s3d.extrude("L bracket", s3d.poly(outline, chamfer=CHAMFER_DISTANCE), THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=-5, y=-10, z=THICKNESS)
s3d.join(base, boss)
import sand3d as s3d
LABEL_WIDTH = 80.0
LABEL_HEIGHT = 50.0
THICKNESS = 2.0
OFFSET = 4.0
CHAMFER_LEN = 0.3
DATA_HOLE_DIAMETER = 12.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 15.0
POCKET_DEPTH = 0.5
BOSS_RADIUS = 5.0
BOSS_HEIGHT = 1.0
PROFILE = s3d.spline([(-40.0, -29.0), (0.0, -29.0), (40.0, -29.0), (44.0, 0.0), (44.0, 25.0), (0.0, 29.0), (-40.0, 29.0), (-44.0, 0.0)], closed=True)
base = s3d.extrude("Label", PROFILE, THICKNESS)
s3d.chamfer(base, CHAMFER_LEN, edges="all", angle=10.0)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=base.face("top").move(x=-40.0, y=-25.0))
boss = s3d.at(s3d.cylinder("Bottom boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=-40.0, y=-25.0, z=-BOSS_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, DATA_HOLE_DIAMETER, on=(-40.0, -25.0))
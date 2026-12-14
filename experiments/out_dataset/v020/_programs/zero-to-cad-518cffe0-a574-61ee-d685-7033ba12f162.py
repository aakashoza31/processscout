import sand3d as s3d
OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
CONDUIT_LENGTH = 80.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 8
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 12.0
TAB_HEIGHT = 10.0
BOSS_RADIUS = WALL_THICKNESS * 2.0
BOSS_HEIGHT = 10.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
TAB_CENTER_X = OUTER_RADIUS - WALL_THICKNESS / 2.0
TAB_X = TAB_CENTER_X + TAB_WIDTH / 2.0
X_CENTER = TAB_X / 2.0

conduit = s3d.cylinder("conduit", OUTER_RADIUS * 2, CONDUIT_LENGTH)
cavity = s3d.cylinder("cavity", INNER_RADIUS * 2, CONDUIT_LENGTH - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(conduit, cavity)
tab = s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, CONDUIT_LENGTH)
tab = s3d.at(tab, x=TAB_X)
s3d.join(conduit, tab)
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
boss = s3d.at(boss, z=-BOSS_HEIGHT)
s3d.join(conduit, boss)
s3d.hole(conduit, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, OUTER_RADIUS - WALL_THICKNESS / 2).move(z=CONDUIT_LENGTH / 2))
s3d.chamfer(conduit, CHAMFER_DISTANCE, edges="side", angle=30)
s3d.transform(conduit, x=-X_CENTER, z=BOSS_HEIGHT)

import sand3d as s3d

OVERALL_DIAMETER = 60.0
OVERALL_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 3.0
RIB_THICKNESS = 1.5
RIB_COUNT = 12
SNAP_TAB_WIDTH = 12.0
SNAP_TAB_THICKNESS = 4.0
SNAP_TAB_LENGTH = 8.0
CHAMFER_SIZE = 0.5
BOSS_DIAMETER = 10.0
BOSS_DEPTH = 6.0

body = s3d.cylinder("body", OVERALL_DIAMETER, OVERALL_HEIGHT)
cavity = s3d.at(s3d.cylinder("inner cavity", OVERALL_DIAMETER - 2 * WALL_THICKNESS, OVERALL_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
boss_cutter = s3d.at(s3d.cylinder("boss cavity", BOSS_DIAMETER, BOSS_DEPTH + WALL_THICKNESS), z=OVERALL_HEIGHT - BOSS_DEPTH - WALL_THICKNESS)
s3d.cut(body, boss_cutter)
tab = s3d.box("snap tab", SNAP_TAB_THICKNESS, SNAP_TAB_WIDTH, SNAP_TAB_LENGTH)
tab = s3d.at(tab, y=OVERALL_DIAMETER / 2 - SNAP_TAB_WIDTH / 2, z=OVERALL_HEIGHT)
tab = s3d.chamfer(tab, CHAMFER_SIZE)
s3d.join(body, tab)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, OVERALL_DIAMETER / 2 + RIB_THICKNESS / 2))
s3d.join(body, ribs)
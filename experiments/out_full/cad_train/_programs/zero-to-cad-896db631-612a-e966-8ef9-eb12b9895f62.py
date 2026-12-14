import sand3d as s3d
CASE_LENGTH = 80.0
CASE_WIDTH = 50.0
CASE_HEIGHT = 20.0
WALL_THICKNESS = 1.5
RECESS_LENGTH = 60.0
RECESS_WIDTH = 40.0
RECESS_DEPTH = 5.0
BOSS_DIAMETER = 6.0
BOSS_HEIGHT = 5.0
BOSS_HOLE_DIAMETER = 3.0
SNAP_TAB_LENGTH = 15.0
SNAP_TAB_WIDTH = 10.0
SNAP_TAB_THICKNESS = WALL_THICKNESS
CHAMFER_DISTANCE = 0.5
inner_length = CASE_LENGTH - 2 * WALL_THICKNESS
inner_width = CASE_WIDTH - 2 * WALL_THICKNESS
case_x = -SNAP_TAB_THICKNESS / 2
case_y = -SNAP_TAB_THICKNESS / 3
boss_x = -CASE_LENGTH / 2 + WALL_THICKNESS + BOSS_DIAMETER / 2 + 5.0 - SNAP_TAB_THICKNESS / 2
boss_y = -CASE_WIDTH / 2 + WALL_THICKNESS + BOSS_DIAMETER / 2 + 5.0 - SNAP_TAB_THICKNESS / 3
case = s3d.at(s3d.box("Case", CASE_LENGTH, CASE_WIDTH, CASE_HEIGHT), x=case_x, y=case_y, z=BOSS_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", inner_length, inner_width, CASE_HEIGHT + WALL_THICKNESS), x=case_x, y=case_y, z=WALL_THICKNESS + BOSS_HEIGHT)
s3d.cut(case, cavity)
s3d.chamfer(case, CHAMFER_DISTANCE, angle=45)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_x, y=boss_y, z=0)
s3d.join(case, boss)
s3d.hole(case, BOSS_HOLE_DIAMETER, on=s3d.Frame((boss_x, boss_y, 0)))
tab_center_y = CASE_WIDTH / 2 - SNAP_TAB_WIDTH / 2 - WALL_THICKNESS - SNAP_TAB_THICKNESS / 3
tab_center_z = CASE_HEIGHT - SNAP_TAB_WIDTH / 2
tab = s3d.at(s3d.box("Snap tab", SNAP_TAB_THICKNESS, SNAP_TAB_LENGTH, SNAP_TAB_WIDTH), x=CASE_LENGTH / 2 + SNAP_TAB_THICKNESS / 2 + case_x, y=tab_center_y, z=tab_center_z)
s3d.join(case, tab)
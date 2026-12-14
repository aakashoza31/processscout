import sand3d as s3d

OVERALL_SIZE = 60.0
ARM_WIDTH = 20.0
THICKNESS = 12.0
BOSS_DIAMETER = 24.0
BOSS_HEIGHT = 16.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 1.5
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 22.0
POCKET_DEPTH = 6.0
POCKET_MARGIN = 8.0
TAB_WIDTH = 30.0
TAB_THICKNESS = 4.0
TAB_HEIGHT = 6.0

cross = s3d.extrude("cross", s3d.rect(ARM_WIDTH, OVERALL_SIZE), THICKNESS)
arm = s3d.at(s3d.extrude("arm", s3d.rect(OVERALL_SIZE, ARM_WIDTH), THICKNESS))
s3d.join(cross, arm)
s3d.chamfer(cross, CHAMFER_DISTANCE, edges="side")
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=THICKNESS)
s3d.join(cross, boss)
s3d.fillet(cross, FILLET_RADIUS, edges="top")
pocket_side = OVERALL_SIZE - POCKET_MARGIN
pocket = s3d.at(s3d.extrude("pocket tool", s3d.rect(pocket_side, pocket_side), POCKET_DEPTH), z=THICKNESS-POCKET_DEPTH)
s3d.cut(cross, pocket)
tab_x = OVERALL_SIZE / 2 - TAB_WIDTH / 2
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), x=tab_x, z=THICKNESS)
s3d.join(cross, tab)
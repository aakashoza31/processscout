import sand3d as s3d

OUTER_RADIUS = 45
FLANGE_THICKNESS = 10
BOSS_RADIUS = 15
BOSS_HEIGHT = 12
HOLE_DIAMETER = 8
HOLE_PATTERN_RADIUS = 25
HOLE_COUNT = 6
CHAMFER_DISTANCE = 1.5
TAB_WIDTH = 8
TAB_LENGTH = 20
TAB_THICKNESS = 5

plate = s3d.cylinder("FlangedPlate", 2 * OUTER_RADIUS, FLANGE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(plate, boss)
tab_profile = s3d.rect(TAB_WIDTH, TAB_LENGTH, chamfer=CHAMFER_DISTANCE)
tab = s3d.at(s3d.extrude("Tab", tab_profile, TAB_THICKNESS), x=OUTER_RADIUS)
s3d.hole(tab, TAB_WIDTH / 2, on=(OUTER_RADIUS, 0))
s3d.join(plate, tab)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))
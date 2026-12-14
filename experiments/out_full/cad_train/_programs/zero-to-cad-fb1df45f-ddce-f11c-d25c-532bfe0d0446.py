import sand3d as s3d

OVERALL_LENGTH = 80
OVERALL_WIDTH = 40
THICKNESS = 5
STEP_LENGTH = 30
STEP_HEIGHT = 10
SLOT_WIDTH = 6
SLOT_LENGTH = OVERALL_LENGTH - STEP_LENGTH - 10
HOLE_DIAMETER = 4
HOLE_SPACING = 20
HOLE_OFFSET_Y = OVERALL_WIDTH / 2
RIB_WIDTH = 5
RIB_HEIGHT = THICKNESS - 2
RIB_SPACING = 10
CHAMFER_DIST = 1
BOSS_DIAMETER = 12
BOSS_HEIGHT = 6
CSK_DIAMETER = 5
CSK_DEPTH = 2
CSK_ANGLE = 30

base = s3d.extrude("Stepped base", s3d.poly([(-40, -25), (40, -25), (40, 15), (-10, 15), (-10, 25), (-40, 25)]), THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), x=-25, y=20, z=THICKNESS)
s3d.join(base, boss)
s3d.chamfer(base, CHAMFER_DIST, edges="top", angle=30)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=THICKNESS, on=s3d.Frame((10, -5, THICKNESS)))
s3d.hole(base, HOLE_DIAMETER, on=[(-20, -5), (0, -5), (20, -5)])
s3d.hole(base, CSK_DIAMETER, on=[(-35, 20), (35, 20)])
import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 20.0
STEP_HEIGHT = 6.0
INNER_DIAMETER_LARGE = 30.0
INNER_DIAMETER_SMALL = 20.0
HOLE_DIAMETER = 3.0
COUNTERSINK_DIAMETER = 6.0
COUNTERSINK_ANGLE = 82.0
HOLE_SPACING = 40.0
CHAMFER_DISTANCE = 1.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 4.0
RIB_SPACING = 20.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 6.0

spacer = s3d.at(s3d.cylinder("Spacer", OUTER_DIAMETER, THICKNESS), z=BOSS_HEIGHT)
large_bore = s3d.at(s3d.cylinder("Large bore", INNER_DIAMETER_LARGE, THICKNESS - STEP_HEIGHT), z=BOSS_HEIGHT)
s3d.cut(spacer, large_bore)
s3d.hole(spacer, INNER_DIAMETER_SMALL, depth=THICKNESS)
s3d.chamfer(spacer, CHAMFER_DISTANCE, edges="top bottom", angle=30)
s3d.hole(spacer, COUNTERSINK_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))

rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), THICKNESS), x=INNER_DIAMETER_SMALL / 2 + RIB_WIDTH / 2, z=BOSS_HEIGHT)
s3d.join(spacer, rib)
boss_radius = OUTER_DIAMETER / 2 - BOSS_DIAMETER / 2 - 5.0
boss = s3d.at(s3d.cylinder("Mounting boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_radius)
s3d.join(spacer, boss)
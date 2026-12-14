import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 40.0
LEAF_THICKNESS = 8.0
CORNER_RADIUS = 5.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 5.0
CLEARANCE_DIAMETER = 10.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 4.0
COUNTERBORE_HOLE_DIAMETER = 3.0
COUNTERBORE_SPACING = 30.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 10.0
FILLET_RADIUS = 1.0

plate = s3d.extrude("Plate", s3d.rect(LEAF_LENGTH, LEAF_WIDTH, r=FILLET_RADIUS), LEAF_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=LEAF_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, CLEARANCE_DIAMETER)
s3d.hole(plate, COUNTERBORE_HOLE_DIAMETER, on=[s3d.Frame((-COUNTERBORE_SPACING / 2, 0, 0), normal=(0, 0, -1)), s3d.Frame((COUNTERBORE_SPACING / 2, 0, 0), normal=(0, 0, -1))])
underside = s3d.Frame((0, 0, 0), normal=(0, 0, -1))
s3d.pocket(plate, s3d.circle(COUNTERBORE_DIAMETER), depth=COUNTERBORE_DEPTH, on=[underside.move(x=-COUNTERBORE_SPACING / 2), underside.move(x=COUNTERBORE_SPACING / 2)])
s3d.pocket(plate, s3d.rect(RIB_WIDTH, RIB_WIDTH), depth=RIB_HEIGHT, on=s3d.grid(7, 3, RIB_SPACING, RIB_SPACING, on=underside))
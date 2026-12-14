import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 8.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
HOLE_EDGE_MARGIN = 10.0
CHAMFER_DISTANCE = 2.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 5.0
RIB_SPACING = 15.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
rib_length = PLATE_WIDTH - 2 * HOLE_EDGE_MARGIN
rib_profile = s3d.rect(RIB_WIDTH, rib_length, chamfer=CHAMFER_DISTANCE)
ribs = s3d.at(s3d.extrude("Rib", rib_profile, RIB_HEIGHT), on=s3d.grid(5, 1, RIB_SPACING).move(z=-RIB_HEIGHT))
s3d.join(plate, ribs)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_SPACING, 2 * HOLE_SPACING))
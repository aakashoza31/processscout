import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
PLATE_THICKNESS = 8.0
BLIND_HOLE_DIAMETER = 10.0
BLIND_HOLE_DEPTH = 4.0
HOLE_PATTERN_SPACING = 30.0
CHAMFER_DISTANCE = 1.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
RIB_SPACING = 10.0
CENTRAL_BOSS_DIAMETER = 12.0
CENTRAL_BOSS_HEIGHT = 4.0

rib_length = OUTER_DIAMETER - 2 * RIB_SPACING
rib_offset = OUTER_DIAMETER / 2 - RIB_SPACING - RIB_WIDTH / 2
plate = s3d.extrude("Plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(plate, INNER_DIAMETER)
rib_x = s3d.at(s3d.box("Raised rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=rib_offset, z=PLATE_THICKNESS)
rib_y = s3d.at(s3d.box("Raised rib", rib_length, RIB_WIDTH, RIB_HEIGHT), y=rib_offset, z=PLATE_THICKNESS)
s3d.join(plate, rib_x, rib_y)
boss = s3d.at(s3d.cylinder("Central boss", CENTRAL_BOSS_DIAMETER, CENTRAL_BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
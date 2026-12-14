import sand3d as s3d

OUTER_DIAMETER = 80.0
BARREL_LENGTH = 100.0
WALL_THICKNESS = 4.0
RIB_RADIUS = 8.0
RIB_LENGTH = BARREL_LENGTH - 20.0
FILLET_RADIUS = 3.0
HOLE_DIAMETER = 6.0
TAP_DRILL_DIAMETER = 4.8
NUM_HOLES = 4
HOLE_PATTERN_RADIUS = OUTER_DIAMETER / 2 - WALL_THICKNESS - 5.0
HOLE_OFFSET_FROM_END = 10.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
cutter_depth = BARREL_LENGTH + 2 * WALL_THICKNESS
rib_start_z = -OUTER_DIAMETER / 2 + WALL_THICKNESS + (BARREL_LENGTH - RIB_LENGTH) / 2

barrel = s3d.cylinder("Barrel", OUTER_DIAMETER, BARREL_LENGTH)
s3d.fillet(barrel, FILLET_RADIUS, edges=["top", "bottom"])
interior = s3d.at(s3d.cylinder("Interior cutter", inner_radius * 2, BARREL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(barrel, interior)
rib = s3d.at(s3d.cylinder("Interior rib", RIB_RADIUS * 2, RIB_LENGTH), z=rib_start_z)
s3d.join(barrel, rib)
s3d.hole(barrel, TAP_DRILL_DIAMETER, depth=cutter_depth, on=s3d.ring(NUM_HOLES, HOLE_PATTERN_RADIUS).move(z=BARREL_LENGTH))
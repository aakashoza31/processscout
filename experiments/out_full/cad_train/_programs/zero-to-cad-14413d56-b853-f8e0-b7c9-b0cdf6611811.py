import sand3d as s3d
OUTER_DIAMETER_MAX = 80.0
INNER_DIAMETER = 30.0
BASE_WALL_THICKNESS = 5.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 8.0
TOTAL_HEIGHT = 20.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 20.0

base_outer_diameter = INNER_DIAMETER + 2 * BASE_WALL_THICKNESS
rib_outer_diameter = base_outer_diameter + 2 * RIB_THICKNESS
part = s3d.tube("base", base_outer_diameter, INNER_DIAMETER, TOTAL_HEIGHT)
rib = s3d.at(s3d.tube("rib", rib_outer_diameter, base_outer_diameter, RIB_HEIGHT), z=(TOTAL_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(part, rib)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=[(-MOUNT_HOLE_OFFSET, 0), (MOUNT_HOLE_OFFSET, 0)])
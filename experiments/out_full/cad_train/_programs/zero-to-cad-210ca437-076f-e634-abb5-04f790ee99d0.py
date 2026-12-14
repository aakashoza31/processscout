import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 10.0
OUTER_BEVEL = 2.0
RIB_WIDTH = 6.0
RIB_COUNT = 6
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_MARGIN = 4.0

radial_length = OUTER_DIAMETER / 2 - INNER_DIAMETER / 2
mount_radius = OUTER_DIAMETER / 2 - OUTER_BEVEL - MOUNT_HOLE_MARGIN
rib_center = INNER_DIAMETER / 2 + RIB_WIDTH / 2
base = s3d.tube("base", OUTER_DIAMETER, INNER_DIAMETER, THICKNESS - OUTER_BEVEL)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, radial_length, THICKNESS / 2), on=s3d.ring(RIB_COUNT, rib_center), z=0)
s3d.join(base, ribs)
top_disk = s3d.at(s3d.cylinder("top_disk", OUTER_DIAMETER - 2 * OUTER_BEVEL, OUTER_BEVEL), z=THICKNESS - OUTER_BEVEL)
s3d.join(base, top_disk)
s3d.hole(base, MOUNT_HOLE_DIA, on=[(mount_radius, 0), (-mount_radius / 2, mount_radius * 0.866), (-mount_radius / 2, -mount_radius * 0.866), (-mount_radius, 0)])
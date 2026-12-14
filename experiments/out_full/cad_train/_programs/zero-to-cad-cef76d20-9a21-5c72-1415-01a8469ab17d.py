import sand3d as s3d

PLATE_SIZE = 80
PLATE_THICKNESS = 8
RIB_WIDTH = 10
RIB_HEIGHT = 4
CENTRAL_HOLE_DIAMETER = 12
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_OFFSET = 15
CHAMFER_SIZE = 1
INTERNAL_RIB_WIDTH = 6
INTERNAL_RIB_HEIGHT = 3
OVERLAP = 0.5

base = s3d.box("Base", PLATE_SIZE, PLATE_SIZE, PLATE_THICKNESS)
outer_height = RIB_HEIGHT + OVERLAP
outer_bottom = PLATE_THICKNESS - OVERLAP
rim = s3d.at(s3d.box("Outer rim", PLATE_SIZE + 2 * RIB_WIDTH, PLATE_SIZE + 2 * RIB_WIDTH, outer_height), z=outer_bottom)
opening = s3d.at(s3d.box("Rim opening", PLATE_SIZE, PLATE_SIZE, outer_height + OVERLAP), z=outer_bottom)
s3d.cut(rim, opening)
s3d.join(base, rim)
internal_height = INTERNAL_RIB_HEIGHT + OVERLAP
internal_bottom = PLATE_THICKNESS + RIB_HEIGHT - OVERLAP
rib_x = s3d.at(s3d.box("Internal rib X", INTERNAL_RIB_WIDTH, PLATE_SIZE, internal_height), z=internal_bottom)
rib_y = s3d.at(s3d.box("Internal rib Y", PLATE_SIZE, INTERNAL_RIB_WIDTH, internal_height), z=internal_bottom)
s3d.join(base, rib_x, rib_y)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_SIZE - 2 * MOUNT_HOLE_OFFSET, PLATE_SIZE - 2 * MOUNT_HOLE_OFFSET))
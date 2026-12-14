import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 6.0
BORE_SIZE = 20.0
CHAMFER_DISTANCE = 2.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 6.0
RIB_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
RIB_SPACING = 12.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 8.0

base = s3d.box("base", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
through_bore = s3d.extrude("square bore", s3d.rect(BORE_SIZE, BORE_SIZE), OUTER_HEIGHT)
s3d.cut(base, through_bore)
lower_bevel = s3d.extrude("lower bore bevel", s3d.rect(BORE_SIZE + 2 * CHAMFER_DISTANCE, BORE_SIZE + 2 * CHAMFER_DISTANCE), CHAMFER_DISTANCE, taper=45)
upper_bevel = s3d.extrude("upper bore bevel", s3d.rect(BORE_SIZE, BORE_SIZE), CHAMFER_DISTANCE, taper=-45)
upper_bevel = s3d.at(upper_bevel, z=OUTER_HEIGHT - CHAMFER_DISTANCE)
s3d.cut(base, lower_bevel, upper_bevel)

rib_count = int((OUTER_LENGTH - 2 * WALL_THICKNESS) // RIB_SPACING)
rib_x = -OUTER_LENGTH / 2 + WALL_THICKNESS + (rib_count - 1) * RIB_SPACING / 2
rib_y = OUTER_WIDTH / 2 + RIB_THICKNESS / 2 - CHAMFER_DISTANCE / 20
negative_side = s3d.grid(rib_count, 1, RIB_SPACING, on=s3d.Frame((rib_x, -rib_y, WALL_THICKNESS)))
positive_side = s3d.grid(rib_count, 1, RIB_SPACING, on=s3d.Frame((rib_x, rib_y, WALL_THICKNESS)))
ribs_a = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT), on=negative_side)
ribs_b = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), RIB_HEIGHT), on=positive_side)
s3d.join(base, ribs_a, ribs_b)

mount_x = OUTER_LENGTH / 2 - MOUNT_HOLE_OFFSET
mount_y = OUTER_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(base, MOUNT_HOLE_DIA, on=[(-mount_x, -mount_y), (mount_x, -mount_y), (-mount_x, mount_y), (mount_x, mount_y)])
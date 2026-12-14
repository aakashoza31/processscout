import sand3d as s3d

MOUNT_WIDTH = 80.0
MOUNT_DEPTH = 80.0
MOUNT_HEIGHT = 20.0
WALL_THICKNESS = 3.0
GAUGE_RECESS_RADIUS = 15.0
GAUGE_RECESS_DEPTH = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 10.0
HOLE_DIAMETER = 5.0
CSK_DIAMETER = 8.0
TAP_DEPTH = 5.0
HOLE_MARGIN = 15.0
CHAMFER_SIZE = 1.0

spacing = MOUNT_WIDTH - 2 * HOLE_MARGIN
cutter_extra_depth = WALL_THICKNESS + TAP_DEPTH + CHAMFER_SIZE
cutter_depth = MOUNT_HEIGHT + cutter_extra_depth
countersink_depth = (CSK_DIAMETER - HOLE_DIAMETER) / 2

mount = s3d.box("PressureGaugeMount", MOUNT_WIDTH, MOUNT_DEPTH, MOUNT_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", MOUNT_WIDTH - 2 * WALL_THICKNESS, MOUNT_DEPTH - 2 * WALL_THICKNESS, MOUNT_HEIGHT + cutter_extra_depth), z=WALL_THICKNESS)
s3d.cut(mount, cavity)

rib_x = s3d.box("Rib", RIB_THICKNESS, MOUNT_DEPTH - 2 * WALL_THICKNESS, RIB_HEIGHT)
rib_x = s3d.at(rib_x, x=MOUNT_WIDTH / 2 - RIB_THICKNESS / 2)
rib_x_other = s3d.transform(s3d.copy(rib_x), mirror="x")
rib_y = s3d.box("Rib", MOUNT_WIDTH - 2 * WALL_THICKNESS, RIB_THICKNESS, RIB_HEIGHT)
rib_y = s3d.at(rib_y, y=MOUNT_DEPTH / 2 - RIB_THICKNESS / 2)
rib_y_other = s3d.transform(s3d.copy(rib_y), mirror="y")
s3d.join(mount, rib_x, rib_x_other, rib_y, rib_y_other)

s3d.hole(mount, HOLE_DIAMETER, depth=WALL_THICKNESS, on=s3d.grid(2, 2, spacing, spacing), csk=(CSK_DIAMETER, 90))
s3d.chamfer(mount, CHAMFER_SIZE, edges="side", angle=45)
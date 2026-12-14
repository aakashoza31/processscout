import sand3d as s3d

LEVER_LENGTH = 80.0
LEVER_WIDTH = 20.0
LEVER_THICKNESS = 10.0
PIVOT_OFFSET = 5.0
PIVOT_RADIUS = 6.0
RIB_WIDTH = 8.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 2.0
CUTOUT_WIDTH = 6.0
CUTOUT_HEIGHT = 12.0
CUTOUT_OFFSET = 4.0
PILOT_HOLE_DIAM = 3.0
PILOT_HOLE_OFFSET_X = 30.0
PILOT_HOLE_OFFSET_Y = 0.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAM = 3.0
MOUNT_HOLE_SPACING = 12.0
MOUNT_HOLE_OFFSET_X = 60.0
MOUNT_HOLE_OFFSET_Y = 0.0

lever = s3d.box("Lever", LEVER_LENGTH, LEVER_WIDTH, LEVER_THICKNESS)
lever = s3d.at(lever, x=0.5, z=6)
s3d.hole(lever, PILOT_HOLE_DIAM, on=(PILOT_HOLE_OFFSET_X - LEVER_LENGTH / 2 + 0.5, PILOT_HOLE_OFFSET_Y))
s3d.hole(lever, MOUNT_HOLE_DIAM, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(x=MOUNT_HOLE_OFFSET_X - LEVER_LENGTH / 2 + 0.5, y=MOUNT_HOLE_OFFSET_Y))
pivot = s3d.cylinder("Pivot", PIVOT_RADIUS * 2, LEVER_THICKNESS + 2)
pivot = s3d.at(pivot, x=-LEVER_LENGTH / 2 + PIVOT_OFFSET + 0.5, y=-(LEVER_THICKNESS + 2) / 2, z=0)
s3d.join(lever, pivot)
rib = s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT)
rib = s3d.at(rib, x=0.5, z=LEVER_THICKNESS + 6)
s3d.join(lever, rib)
cutout_center_x = LEVER_LENGTH / 2 - CUTOUT_OFFSET + 0.5
cutout_center_y = -LEVER_WIDTH / 2 + CUTOUT_WIDTH / 2
cutout_x_min = cutout_center_x - CUTOUT_WIDTH / 2
cutout_x_max = cutout_center_x + CUTOUT_WIDTH / 2
outer_y = -LEVER_WIDTH / 2
cutout_y_max = cutout_center_y + CUTOUT_HEIGHT / 2
cutout_profile = s3d.poly([(cutout_x_min, outer_y - CHAMFER_SIZE), (cutout_x_max, outer_y - CHAMFER_SIZE), (cutout_x_max, outer_y), (cutout_x_max - CHAMFER_SIZE, outer_y + CHAMFER_SIZE), (cutout_x_max - CHAMFER_SIZE, cutout_y_max), (cutout_x_min + CHAMFER_SIZE, cutout_y_max), (cutout_x_min + CHAMFER_SIZE, outer_y + CHAMFER_SIZE), (cutout_x_min, outer_y)])
cutout = s3d.extrude("Cutout", cutout_profile, LEVER_THICKNESS + 2)
cutout = s3d.at(cutout, z=5)
s3d.cut(lever, cutout)
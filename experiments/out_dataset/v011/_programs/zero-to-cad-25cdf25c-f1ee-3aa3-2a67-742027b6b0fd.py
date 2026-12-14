import sand3d as s3d

SPRUE_HEIGHT = 45.0
SPRUE_BOTTOM_RADIUS = 15.0
SPRUE_TOP_RADIUS = 6.0
BASE_THICKNESS = 8.0
BASE_WIDTH = 70.0
BASE_LENGTH = 100.0
BASE_FILLET = 3.0
EDGE_CHAMFER = 2.0
VENT_HOLE_DIA = 4.0
VENT_ROWS = 3
VENT_COLUMNS = 5
VENT_SPACING = 12.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0

sprue_thickness = SPRUE_BOTTOM_RADIUS - SPRUE_TOP_RADIUS
sprue_center_x = (SPRUE_BOTTOM_RADIUS + SPRUE_TOP_RADIUS) / 2
z_lift = SPRUE_HEIGHT - BASE_THICKNESS
base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_FILLET), BASE_THICKNESS)
base = s3d.at(base, z=z_lift)
s3d.hole(base, VENT_HOLE_DIA, on=s3d.grid(VENT_COLUMNS, VENT_ROWS, VENT_SPACING, VENT_SPACING))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, BASE_LENGTH - 2 * MOUNT_HOLE_OFFSET, BASE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
sprue = s3d.cylinder("Sprue", 2 * SPRUE_HEIGHT, sprue_thickness)
sprue = s3d.at(sprue, x=sprue_center_x - sprue_thickness / 2, z=SPRUE_HEIGHT, ry=90)
sprue = s3d.chamfer(sprue, EDGE_CHAMFER, edges="all")
base = s3d.join(base, sprue)

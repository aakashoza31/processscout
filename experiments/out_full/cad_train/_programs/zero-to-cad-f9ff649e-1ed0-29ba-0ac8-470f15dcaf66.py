import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
OUTER_CHAMFER = 2.0
TAB_LENGTH = 20.0
TAB_WIDTH = 10.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 10.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
RIB_SPACING = 20.0

c = OUTER_CHAMFER
half_length = PLATE_LENGTH / 2
half_width = PLATE_WIDTH / 2
tab_end = half_length + TAB_LENGTH
half_tab_width = TAB_WIDTH / 2
outline = [
    (-half_length + c - TAB_LENGTH / 2 + 0.5, -half_width),
    (half_length - c - TAB_LENGTH / 2 + 0.5, -half_width),
    (half_length - TAB_LENGTH / 2 + 0.5, -half_width + c),
    (half_length - TAB_LENGTH / 2 + 0.5, -half_tab_width - c),
    (half_length + c - TAB_LENGTH / 2 + 0.5, -half_tab_width),
    (tab_end - c - TAB_LENGTH / 2 + 0.5, -half_tab_width),
    (tab_end - TAB_LENGTH / 2 + 0.5, -half_tab_width + c),
    (tab_end - TAB_LENGTH / 2 + 0.5, half_tab_width - c),
    (tab_end - c - TAB_LENGTH / 2 + 0.5, half_tab_width),
    (half_length + c - TAB_LENGTH / 2 + 0.5, half_tab_width),
    (half_length - TAB_LENGTH / 2 + 0.5, half_tab_width + c),
    (half_length - TAB_LENGTH / 2 + 0.5, half_width - c),
    (half_length - c - TAB_LENGTH / 2 + 0.5, half_width),
    (-half_length + c - TAB_LENGTH / 2 + 0.5, half_width),
    (-half_length - TAB_LENGTH / 2 + 0.5, half_width - c),
    (-half_length - TAB_LENGTH / 2 + 0.5, -half_width + c),
]
plate = s3d.at(s3d.extrude("Plate", s3d.poly(outline), PLATE_THICKNESS), z=PLATE_THICKNESS / 2)
holes = s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET).move(x=-TAB_LENGTH / 2 + 0.5)
s3d.hole(plate, MOUNT_HOLE_DIA, on=holes)

rib_profile_length = PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET
num_ribs = int((PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET) // RIB_SPACING)
rib = s3d.box("rib", RIB_THICKNESS, rib_profile_length, RIB_HEIGHT + PLATE_THICKNESS / 2)
rib_on = s3d.grid(num_ribs, 1, RIB_SPACING).move(x=-TAB_LENGTH / 2 + 0.5)
s3d.join(plate, s3d.at(rib, on=rib_on))
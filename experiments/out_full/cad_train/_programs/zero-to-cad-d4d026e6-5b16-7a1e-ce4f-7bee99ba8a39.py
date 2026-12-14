import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0
OCTAGON_DIAMETER = 30.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0

base = s3d.extrude("Assembly", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
top_rib_y = PLATE_WIDTH / 2 - RIB_WIDTH / 2
side_rib_x = PLATE_LENGTH / 2 - RIB_WIDTH / 2
ribs = [
    s3d.box("top rib", PLATE_LENGTH, RIB_WIDTH, RIB_HEIGHT),
    s3d.at(s3d.box("bottom rib", PLATE_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=-top_rib_y),
    s3d.at(s3d.box("left rib", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT), x=-side_rib_x),
    s3d.at(s3d.box("right rib", RIB_WIDTH, PLATE_WIDTH, RIB_HEIGHT), x=side_rib_x),
]
# Place the top and bottom edge rails symmetrically and the side rails at the long edges.
ribs[0] = s3d.at(ribs[0], y=top_rib_y)
x_count = int((PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET) / RIB_SPACING) + 1
y_count = int((PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET) / RIB_SPACING) + 1
x_start = -PLATE_LENGTH / 2 + MOUNT_HOLE_OFFSET
x_center = x_start + (x_count - 1) * RIB_SPACING / 2
ribs.append(s3d.at(s3d.box("grid rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(x_count, y_count, RIB_SPACING, RIB_SPACING).move(x=x_center), z=0))
s3d.join(base, ribs)
cutter = s3d.at(s3d.extrude("octagon cutter", s3d.polygon(8, OCTAGON_DIAMETER), PLATE_THICKNESS + 2 * RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.cut(base, cutter)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
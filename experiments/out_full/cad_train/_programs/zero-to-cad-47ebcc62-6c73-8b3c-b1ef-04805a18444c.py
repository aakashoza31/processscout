import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
HEIGHT = 30.0
WALL_THICKNESS = 3.0
LATCH_TAB_WIDTH = 20.0
LATCH_TAB_HEIGHT = 5.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_HEIGHT = 12.0
VENT_SLOT_SPACING = 8.0
TRAY_HEIGHT = 5.0
TRAY_MARGIN = 6.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_COUNTERBORE_DIA = 6.0
MOUNT_HOLE_COUNTERBORE_DEPTH = 2.0
MOUNT_HOLE_SPACING_X = 30.0
MOUNT_HOLE_SPACING_Y = 20.0
CHAMFER_DISTANCE = 0.2
GAP_WIDTH = 0.5

outer = s3d.box("outer", OUTER_WIDTH, OUTER_DEPTH, HEIGHT)
inner = s3d.box("inner", OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_DEPTH - 2 * WALL_THICKNESS, HEIGHT + WALL_THICKNESS)
s3d.at(inner, z=0)
s3d.cut(outer, inner)

tray = s3d.at(s3d.box("tray", OUTER_WIDTH - 2 * TRAY_MARGIN, OUTER_DEPTH - 2 * TRAY_MARGIN, TRAY_HEIGHT), z=WALL_THICKNESS)
s3d.join(outer, tray)

latch_center_y = OUTER_DEPTH / 2 - WALL_THICKNESS - LATCH_TAB_HEIGHT / 2
latch = s3d.at(s3d.box("latch", LATCH_TAB_WIDTH, LATCH_TAB_HEIGHT, HEIGHT), y=latch_center_y)
s3d.join(outer, latch)

num_slots = 9
start_x = -OUTER_WIDTH / 2 + WALL_THICKNESS + VENT_SLOT_SPACING / 2
vent = s3d.box("vent", VENT_SLOT_WIDTH, WALL_THICKNESS * 2, VENT_SLOT_HEIGHT)
vent = s3d.at(vent, z=HEIGHT / 2)
vents = s3d.at(vent, on=s3d.grid(num_slots, 1, VENT_SLOT_SPACING).move(x=start_x, y=OUTER_DEPTH / 2 - WALL_THICKNESS / 2))
s3d.cut(outer, vents)

mounts = s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y).move(z=HEIGHT)
s3d.hole(outer, MOUNT_HOLE_DIAMETER, depth=HEIGHT + WALL_THICKNESS, cbore=(MOUNT_HOLE_COUNTERBORE_DIA, MOUNT_HOLE_COUNTERBORE_DEPTH), on=mounts)

gap_depth = OUTER_DEPTH / 2 - WALL_THICKNESS - 0.2
gap = s3d.at(s3d.box("split_gap", GAP_WIDTH, gap_depth + WALL_THICKNESS, HEIGHT * 0.8), y=OUTER_DEPTH / 2 - gap_depth / 2 + WALL_THICKNESS / 2)
s3d.cut(outer, gap)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=1.0)
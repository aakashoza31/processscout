import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
PCB_CLEARANCE_HEIGHT = 5.0
LATCH_TAB_WIDTH = 20.0
LATCH_TAB_HEIGHT = 15.0
LATCH_THICKNESS = 5.0
LATCH_CENTER_Z = 0.0
LATCH_SLOT_WIDTH = 8.0
LATCH_SLOT_HEIGHT = 2.0
LATCH_SLOT_DEPTH = 3.0
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_SPACING_X = 30.0
MOUNT_SPACING_Z = 20.0
CHAMFER_DISTANCE = 0.7

inner_length = OUTER_LENGTH - 2 * WALL_THICKNESS
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
floor_top_z = WALL_THICKNESS + PCB_CLEARANCE_HEIGHT
latch_face_center_z = OUTER_HEIGHT / 2 + LATCH_CENTER_Z
latch_bottom_z = latch_face_center_z - LATCH_TAB_HEIGHT / 2
latch_slot_center_z = latch_face_center_z + LATCH_CENTER_Z
mount_center_z = OUTER_HEIGHT / 2
boolean_clearance = WALL_THICKNESS
cavity_cutter_height = OUTER_HEIGHT - floor_top_z + boolean_clearance

case = s3d.box("enclosure", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("cavity", inner_length, inner_width, cavity_cutter_height), z=floor_top_z)
s3d.cut(case, cavity)
latch = s3d.at(s3d.box("latch", LATCH_TAB_WIDTH, LATCH_THICKNESS, LATCH_TAB_HEIGHT), y=-OUTER_WIDTH / 2 - LATCH_THICKNESS / 2, z=latch_bottom_z)
s3d.join(case, latch)
slot = s3d.at(s3d.box("slot", LATCH_SLOT_WIDTH, LATCH_SLOT_DEPTH + boolean_clearance, LATCH_SLOT_HEIGHT), y=-OUTER_WIDTH / 2 - LATCH_THICKNESS + LATCH_SLOT_DEPTH / 2, z=latch_slot_center_z)
s3d.cut(case, slot)
hole_plane = s3d.Frame((0, -OUTER_WIDTH / 2, mount_center_z), normal=(0, -1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(2, 2, MOUNT_SPACING_X, MOUNT_SPACING_Z, on=hole_plane)
s3d.hole(case, MOUNT_HOLE_DIAMETER, depth=OUTER_WIDTH + 2 * boolean_clearance, on=hole_frames)
s3d.chamfer(case, CHAMFER_DISTANCE, angle=30)

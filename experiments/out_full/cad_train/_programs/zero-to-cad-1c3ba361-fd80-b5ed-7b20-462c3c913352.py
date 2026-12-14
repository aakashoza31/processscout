import sand3d as s3d

OUTER_DIAMETER = 60.0
WALL_THICKNESS = 5.0
HEIGHT = 40.0
GROOVE_DEPTH = 4.0
GROOVE_WIDTH = 30.0
GROOVE_POSITION_Z = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 25.0
CHAMFER_SIZE = 1.0

shell = s3d.tube("Shell", OUTER_DIAMETER, OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT)
groove_cutter_width = GROOVE_DEPTH + WALL_THICKNESS / 2
groove_x = OUTER_DIAMETER / 2 - GROOVE_DEPTH / 2 + WALL_THICKNESS / 4
groove = s3d.box("groove cutter", groove_cutter_width, OUTER_DIAMETER, GROOVE_WIDTH)
groove = s3d.at(groove, x=groove_x, z=GROOVE_POSITION_Z - HEIGHT / 2 - GROOVE_WIDTH / 2)
shell = s3d.cut(shell, groove)
hole_frame_low = s3d.Frame((OUTER_DIAMETER / 2, 0, GROOVE_POSITION_Z - MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0), up=(0, 0, 1))
hole_frame_high = s3d.Frame((OUTER_DIAMETER / 2, 0, GROOVE_POSITION_Z + MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(shell, MOUNT_HOLE_DIAMETER, on=[hole_frame_low, hole_frame_high])
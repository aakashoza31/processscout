import sand3d as s3d

ENCLOSURE_LENGTH = 80.0
ENCLOSURE_WIDTH = 50.0
ENCLOSURE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 5.0
GROOVE_OFFSET_FROM_BOTTOM = 6.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_SPACING = 30.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 4.0
POCKET_CORNER_RADIUS = 3.0

body = s3d.extrude("Enclosure", s3d.rect(ENCLOSURE_LENGTH, ENCLOSURE_WIDTH), ENCLOSURE_HEIGHT)
body = s3d.shell(body, WALL_THICKNESS, open="top bottom")
groove_height = ENCLOSURE_HEIGHT - 2 * WALL_THICKNESS - GROOVE_OFFSET_FROM_BOTTOM
groove_center_z = WALL_THICKNESS + GROOVE_OFFSET_FROM_BOTTOM
groove_cutter_depth = GROOVE_DEPTH + 2 * WALL_THICKNESS
groove_cutter = s3d.at(s3d.box("groove cutter", groove_cutter_depth, GROOVE_WIDTH, groove_height), x=ENCLOSURE_LENGTH / 2 - GROOVE_DEPTH + groove_cutter_depth / 2, z=groove_center_z)
body = s3d.cut(body, groove_cutter)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)

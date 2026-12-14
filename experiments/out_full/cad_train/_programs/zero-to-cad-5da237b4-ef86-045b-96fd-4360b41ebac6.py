import sand3d as s3d
PANEL_WIDTH = 80
PANEL_HEIGHT = 60
PANEL_THICKNESS = 4
FRAME_WALL_THICKNESS = 5
HOLE_DIAMETER = 8
HOLE_SPACING = 12
HOLE_COUNT = 6
CHAMFER_SIZE = 1
MOUNT_HOLE_DIAMETER = 6

inner_width = PANEL_WIDTH - 2 * FRAME_WALL_THICKNESS
inner_height = PANEL_HEIGHT - 2 * FRAME_WALL_THICKNESS
frame = s3d.extrude("Frame", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, chamfer=CHAMFER_SIZE), PANEL_THICKNESS)
opening = s3d.extrude("Opening", s3d.rect(inner_width, inner_height, chamfer=CHAMFER_SIZE), PANEL_THICKNESS)
s3d.cut(frame, opening)
s3d.hole(frame, MOUNT_HOLE_DIAMETER, on=[(-PANEL_WIDTH / 2, -PANEL_HEIGHT / 2), (-PANEL_WIDTH / 2, PANEL_HEIGHT / 2), (PANEL_WIDTH / 2, -PANEL_HEIGHT / 2), (PANEL_WIDTH / 2, PANEL_HEIGHT / 2), (-inner_width / 2, -inner_height / 2), (-inner_width / 2, inner_height / 2), (inner_width / 2, -inner_height / 2), (inner_width / 2, inner_height / 2)])
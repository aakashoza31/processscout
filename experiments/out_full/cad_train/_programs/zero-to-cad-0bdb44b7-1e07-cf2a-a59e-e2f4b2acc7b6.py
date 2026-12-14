import sand3d as s3d

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 80.0
PANEL_THICKNESS = 2.0
WALL_THICKNESS = 0.6
CHAMFER_SIZE = 0.3

inner_width = PANEL_WIDTH - 2 * WALL_THICKNESS
inner_height = PANEL_HEIGHT - 2 * WALL_THICKNESS
frame = s3d.extrude("panel_frame", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, chamfer=CHAMFER_SIZE), PANEL_THICKNESS, both=True)
opening = s3d.extrude("opening", s3d.rect(inner_width, inner_height, chamfer=CHAMFER_SIZE), PANEL_THICKNESS, both=True)
s3d.cut(frame, opening)
s3d.at(frame, z=PANEL_THICKNESS / 2)
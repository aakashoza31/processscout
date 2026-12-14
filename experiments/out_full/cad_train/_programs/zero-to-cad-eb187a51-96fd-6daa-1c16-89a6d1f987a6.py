import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 80.0
PANEL_THICKNESS = 4.0
HOLE_DIAMETER = 5.0
HOLE_GRID_ROWS = 3
HOLE_GRID_COLS = 3
HOLE_GRID_SPACING = 20.0
POCKET_DEPTH = 2.0
POCKET_MARGIN = 10.0
CONNECTOR_SLOT_WIDTH = 4.0
CONNECTOR_SLOT_LENGTH = 30.0
CHAMFER_DISTANCE = 1.0

pocket_width = PANEL_WIDTH - 2 * POCKET_MARGIN
pocket_height = PANEL_HEIGHT - 2 * POCKET_MARGIN
panel = s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
pocket_tool = s3d.extrude("pocket", s3d.rect(pocket_width, pocket_height), POCKET_DEPTH)
pocket_tool = s3d.at(pocket_tool, z=PANEL_THICKNESS - POCKET_DEPTH)
s3d.cut(panel, pocket_tool)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLE_GRID_COLS, HOLE_GRID_ROWS, HOLE_GRID_SPACING, HOLE_GRID_SPACING))
slot = s3d.extrude("connector_slot", s3d.rect(CONNECTOR_SLOT_WIDTH, CONNECTOR_SLOT_LENGTH), POCKET_DEPTH)
slot_frames = [s3d.Frame((-PANEL_WIDTH / 2 + CONNECTOR_SLOT_WIDTH / 2, 0, PANEL_THICKNESS - POCKET_DEPTH)), s3d.Frame((PANEL_WIDTH / 2 - CONNECTOR_SLOT_WIDTH / 2, 0, PANEL_THICKNESS - POCKET_DEPTH))]
s3d.cut(panel, s3d.at(slot, on=slot_frames))
s3d.chamfer(panel, CHAMFER_DISTANCE)

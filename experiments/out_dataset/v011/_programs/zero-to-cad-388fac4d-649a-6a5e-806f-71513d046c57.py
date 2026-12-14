import sand3d as s3d
import math

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 50.0
PANEL_THICKNESS = 6.0
FLANGE_WIDTH = 12.0
VENT_SLOT_WIDTH = 6.0
VENT_SLOT_HEIGHT = 12.0
VENT_SLOT_SPACING_X = 8.0
VENT_SLOT_SPACING_Y = 14.0
NUM_VENT_COLS = 6
NUM_VENT_ROWS = 3
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 20.0
CHAMFER_SIZE = 0.8

overall_width = PANEL_WIDTH + 2 * FLANGE_WIDTH
panel = s3d.extrude("panel", s3d.rect(overall_width, PANEL_HEIGHT), PANEL_THICKNESS)
vent_frames = s3d.grid(NUM_VENT_COLS, NUM_VENT_ROWS, VENT_SLOT_SPACING_X, VENT_SLOT_SPACING_Y, on=panel.face("top"))
s3d.pocket(panel, s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), depth=PANEL_THICKNESS, on=vent_frames)
s3d.hole(panel, MOUNT_HOLE_DIAMETER, on=[(-36, 0), (36, 0)])
s3d.chamfer(panel, CHAMFER_SIZE, angle=60)
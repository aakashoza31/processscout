import sand3d as s3d
import math

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 8.0
DRAFT_ANGLE = 5.0
POCKET_WIDTH = 40.0
POCKET_HEIGHT = 20.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
NUM_HOLES = 5
CHAMFER_DISTANCE = 0.5

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS, taper=DRAFT_ANGLE)
s3d.pocket(panel, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=PANEL_THICKNESS / 2, on=panel.face("bottom"))
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(1, NUM_HOLES, 0, HOLE_SPACING))
s3d.chamfer(panel, CHAMFER_DISTANCE, angle=30)

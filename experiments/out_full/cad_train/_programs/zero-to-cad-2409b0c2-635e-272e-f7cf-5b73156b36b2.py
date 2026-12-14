import sand3d as s3d

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 80.0
PLATE_THICKNESS = 3.0
RIB_THICKNESS = 2.0
TOTAL_THICKNESS = PLATE_THICKNESS + RIB_THICKNESS
RIB_OFFSET = 5.0
NOTCH_WIDTH = 15.0
NOTCH_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
HOLE_ROWS = 4
HOLE_COLUMNS = 2
ROW_SPACING = 12.0
COL_SPACING = 30.0
FILLET_RADIUS = 1.0

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), TOTAL_THICKNESS)
inner_width = PANEL_WIDTH - 2 * RIB_OFFSET
inner_height = PANEL_HEIGHT - 2 * RIB_OFFSET
s3d.pocket(panel, s3d.rect(inner_width, inner_height), depth=RIB_THICKNESS, on=panel.face("top"))
notch = s3d.extrude("notch", s3d.rect(RIB_THICKNESS + 1.0, NOTCH_WIDTH), NOTCH_HEIGHT)
s3d.cut(panel, s3d.at(notch, x=PANEL_WIDTH / 2 - RIB_THICKNESS / 2, z=(TOTAL_THICKNESS - NOTCH_HEIGHT) / 2))
s3d.hole(panel, HOLE_DIAMETER, on=[(-15, -18), (15, -18), (0, -6), (30, -6), (-15, 6), (15, 6), (0, 18), (30, 18)])
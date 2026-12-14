import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
LIP_HEIGHT = 3.0
LIP_WIDTH = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 10.0
HOLE_COUNT = 6
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 10.0
TAB_THICKNESS = 4.0
TAB_HEIGHT = 8.0
RIB_THICKNESS = 2.0
RIB_SPACING = 15.0

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS)
lip = s3d.extrude("lip", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), LIP_HEIGHT)
lip = s3d.at(lip, z=PANEL_THICKNESS)
opening = s3d.extrude("lip opening", s3d.rect(PANEL_WIDTH - 2 * LIP_WIDTH, PANEL_HEIGHT - 2 * LIP_WIDTH), LIP_HEIGHT + 2 * CHAMFER_DISTANCE)
opening = s3d.at(opening, z=PANEL_THICKNESS - CHAMFER_DISTANCE)
lip = s3d.cut(lip, opening)
s3d.join(panel, lip)
s3d.chamfer(panel, CHAMFER_DISTANCE)

tabs = s3d.extrude("mounting tabs", s3d.rect(TAB_THICKNESS, TAB_WIDTH), TAB_HEIGHT)
tabs = s3d.at(tabs, on=s3d.grid(2, 1, PANEL_WIDTH - TAB_THICKNESS), z=PANEL_THICKNESS + LIP_HEIGHT / 2)
s3d.join(panel, tabs)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
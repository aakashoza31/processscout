import sand3d as s3d
PANEL_WIDTH = 100.0
PANEL_HEIGHT = 80.0
PANEL_THICKNESS = 4.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 30.0
POCKET_MARGIN = 10.0
HOLE_DIAMETER = 4.0
HOLE_CHAMFER = 0.5
GRID_ROWS = 8
GRID_COLS = 6
ROW_SPACING = 8.0
COL_SPACING = 12.0
STAGGER_OFFSET = COL_SPACING / 2.0
# Four matching semicircular outline runs expand the 100 by 60 straight-sided panel.
ARC_RADIUS = 7.07
OUTLINE_POINTS = [(-PANEL_WIDTH/2, -PANEL_HEIGHT/2+10), (PANEL_WIDTH/2, -PANEL_HEIGHT/2+10), s3d.arc(center=(PANEL_WIDTH/2+5, -PANEL_HEIGHT/2+15), r=ARC_RADIUS, start=-135, end=45), (PANEL_WIDTH/2+10, PANEL_HEIGHT/2-20), s3d.arc(center=(PANEL_WIDTH/2+5, PANEL_HEIGHT/2-15), r=ARC_RADIUS, start=45, end=225), (-PANEL_WIDTH/2, PANEL_HEIGHT/2-10), s3d.arc(center=(-PANEL_WIDTH/2-5, PANEL_HEIGHT/2-15), r=ARC_RADIUS, start=-45, end=135), (-PANEL_WIDTH/2-10, -PANEL_HEIGHT/2+20), s3d.arc(center=(-PANEL_WIDTH/2-5, -PANEL_HEIGHT/2+15), r=ARC_RADIUS, start=135, end=315)]
panel = s3d.extrude("Panel", s3d.poly(OUTLINE_POINTS), PANEL_THICKNESS)
pocket_width = PANEL_WIDTH - 2 * POCKET_MARGIN
pocket_height = PANEL_HEIGHT - 2 * POCKET_MARGIN
s3d.pocket(panel, s3d.rect(pocket_width, pocket_height), depth=PANEL_THICKNESS-0.5, on=panel.face("top"))
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(GRID_COLS, GRID_ROWS, COL_SPACING, ROW_SPACING, stagger=True).move(x=-PANEL_WIDTH/2+POCKET_MARGIN, y=-PANEL_HEIGHT/2+POCKET_MARGIN+((GRID_ROWS-1)*ROW_SPACING)/2))
s3d.chamfer(panel, HOLE_CHAMFER, edges="side", angle=30)
import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 80
PANEL_THICKNESS = 5
HOLE_DIAMETER = 7
HOLE_FILLET = 0.5
HOLE_SPACING = 12
EDGE_MARGIN = 15

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), PANEL_THICKNESS)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(6, 1, HOLE_SPACING).move(x=EDGE_MARGIN))
s3d.fillet(panel, HOLE_FILLET, edges="side")
import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 120
PANEL_THICKNESS = 10
CORNER_RADIUS = 5
NOTCH_WIDTH = 20
NOTCH_HEIGHT = 5
HOLE_DIAMETER = 8
HOLE_SPACING_Y = 20
HOLE_ROWS = 5
STAGGER_OFFSET = 10
HOLE_FILLET_RADIUS = 0.5
POCKET_WIDTH = 30
POCKET_HEIGHT = 40
POCKET_DEPTH = 5

panel = s3d.extrude("panel", s3d.poly([(-40, -60), (40, -60), (40, 55), (20, 55), (20, 60), (-20, 60), (-20, 55), (-40, 55)]), PANEL_THICKNESS)
s3d.pocket(panel, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=PANEL_THICKNESS, on=panel.face("top"))
s3d.hole(panel, HOLE_DIAMETER, on=[(-5, -45), (5, -35), (-5, -25), (5, -15), (-5, -5), (5, 5), (-5, 15), (5, 25), (-5, 35), (5, 45)])
s3d.fillet(panel, HOLE_FILLET_RADIUS, edges="side")
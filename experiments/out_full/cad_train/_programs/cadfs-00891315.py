import sand3d as s3d
PANEL_HALF_WIDTH = 150.0
PANEL_HALF_HEIGHT = 100.0
CORNER_RADIUS = 25.0
PANEL_THICKNESS = 15.0
EXTRUDE_OFFSET = 25.0
EDGE_FILLET_RADIUS = 10.0
HOLE_DIAMETER = 3.0
PANEL_WIDTH = 2.0 * PANEL_HALF_WIDTH
PANEL_HEIGHT = 2.0 * PANEL_HALF_HEIGHT

def panel(center_x):
    plate = s3d.at(s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, r=CORNER_RADIUS), PANEL_THICKNESS), x=center_x, z=0)
    s3d.soften(plate, EDGE_FILLET_RADIUS, angle=30)
    s3d.hole(plate, HOLE_DIAMETER, on=[(center_x, 0), (center_x, -PANEL_HALF_HEIGHT + HOLE_DIAMETER / 2), (center_x, PANEL_HALF_HEIGHT - HOLE_DIAMETER / 2), (center_x - PANEL_HALF_WIDTH + HOLE_DIAMETER / 2, 0), (center_x + PANEL_HALF_WIDTH - HOLE_DIAMETER / 2, 0)], depth=PANEL_THICKNESS + 4)
    return plate
left = panel(-PANEL_HALF_WIDTH)
right = panel(PANEL_HALF_WIDTH)
import sand3d as s3d

OVERALL_WIDTH = 609.6
OVERALL_HEIGHT = 2006.6
OVERALL_DEPTH = 34.925
PANEL_WIDTH = 406.4
PANEL_HEIGHT = 538.2625
RECESS_DEPTH = 15.08
DRAFT_ANGLE = 45.0
EPSILON = 0.01
PANEL_SIDE_OFFSET = (OVERALL_WIDTH - PANEL_WIDTH) / 2
HALF_DEPTH = OVERALL_DEPTH / 2

body = s3d.box("Panel", OVERALL_WIDTH, OVERALL_DEPTH, OVERALL_HEIGHT)

# Each face opening narrows by the recess depth at its floor.  The back
# openings are placed on the opposite depth face and turned to face inward.
for bottom in (214.3125, 790.575, 1366.8375):
    x = -OVERALL_WIDTH / 2 + PANEL_SIDE_OFFSET + PANEL_WIDTH / 2
    z = bottom + PANEL_HEIGHT / 2
    front = s3d.extrude("Front recess tool", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), RECESS_DEPTH, taper=DRAFT_ANGLE)
    front = s3d.at(front, x=x, y=HALF_DEPTH + EPSILON, z=z, rx=90)
    s3d.cut(body, front)
    back = s3d.extrude("Back recess tool", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT), RECESS_DEPTH, taper=DRAFT_ANGLE)
    back = s3d.at(back, x=x, y=-HALF_DEPTH - EPSILON, z=z, rx=-90)
    s3d.cut(body, back)
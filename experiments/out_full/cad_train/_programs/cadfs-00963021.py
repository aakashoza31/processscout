import sand3d as s3d
import math

BODY_RADIUS = 21.5
TOP_RADIUS = 12.5
BARREL_HEIGHT = 30.0
TAPER_HEIGHT = 25.0
THROUGH_HOLE_DIAMETER = 9.0
COUNTERBORE_DIAMETER = 15.0
COUNTERBORE_DEPTH = 8.0
PANEL_LEFT = -45.0
PANEL_RIGHT = 40.03
PANEL_HEIGHT = 45.0
PANEL_DEPTH = 3.0
EDGE_RADIUS = 3.0

body = s3d.cylinder("Part", BODY_RADIUS * 2, BARREL_HEIGHT)
taper = s3d.at(s3d.cone("taper", BODY_RADIUS * 2, TAPER_HEIGHT, d2=TOP_RADIUS * 2), z=BARREL_HEIGHT)
s3d.join(body, taper)
s3d.hole(body, THROUGH_HOLE_DIAMETER, depth=BARREL_HEIGHT + TAPER_HEIGHT)
s3d.hole(body, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=body.face("top"))
panel = s3d.box("panel cutter", PANEL_RIGHT - PANEL_LEFT, PANEL_DEPTH, PANEL_HEIGHT)
panel = s3d.at(panel, x=(PANEL_LEFT + PANEL_RIGHT) / 2, y=BODY_RADIUS - PANEL_DEPTH / 2, z=0)
s3d.cut(body, panel)
s3d.chamfer(body, EDGE_RADIUS, angle=25)

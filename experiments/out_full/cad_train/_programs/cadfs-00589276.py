import sand3d as s3d

OUTER_RADIUS = 200
INNER_RADIUS = 150
OUTER_CENTER_X = 4.5
INNER_CENTER_X = 0
BODY_HEIGHT = 100
FLOOR_THICKNESS = 20
OUTER_CHAMFER_WIDTH = 10
RIM_FILLET_RADIUS = 5
RADIAL_SEGMENTS = 256

body = s3d.extrude("Cup", s3d.circle(OUTER_RADIUS * 2), BODY_HEIGHT)
cavity = s3d.at(s3d.extrude("cavity", s3d.circle(INNER_RADIUS * 2), BODY_HEIGHT - FLOOR_THICKNESS), x=INNER_CENTER_X - OUTER_CENTER_X, z=FLOOR_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, OUTER_CHAMFER_WIDTH, edges="top", angle=30)
s3d.soften(body, RIM_FILLET_RADIUS, angle=30)

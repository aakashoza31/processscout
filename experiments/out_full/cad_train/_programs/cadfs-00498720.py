import sand3d as s3d

INNER_HEX_RADIUS = 51.8
OUTER_HEX_RADIUS = 56.8
FLOOR_THICKNESS = 5.8
OVERALL_DEPTH = 25.8
CAVITY_DEPTH = OVERALL_DEPTH - FLOOR_THICKNESS

body = s3d.extrude("Hexagonal tray", s3d.polygon(6, 2 * OUTER_HEX_RADIUS), OVERALL_DEPTH)
s3d.pocket(body, s3d.polygon(6, 2 * INNER_HEX_RADIUS), depth=CAVITY_DEPTH, on=body.face("top"))
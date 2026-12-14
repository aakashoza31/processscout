import sand3d as s3d
OUTER_WIDTH = 110
OUTER_DEPTH = 56
INNER_WIDTH = 103.5
INNER_DEPTH = 49.5
BASE_THICKNESS = 2
RIM_HEIGHT = 4.3
CORNER_RADIUS = 3
BOTTOM_EDGE_RADIUS = 1
body = s3d.extrude("Tray", s3d.rect(OUTER_WIDTH, OUTER_DEPTH, r=CORNER_RADIUS), BASE_THICKNESS + RIM_HEIGHT)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(INNER_WIDTH, INNER_DEPTH), RIM_HEIGHT + 1), z=BASE_THICKNESS)
s3d.cut(body, cavity)
s3d.fillet(body, BOTTOM_EDGE_RADIUS, edges="bottom")
import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 20.0
RIM_HEIGHT = 12.0
HUB_HEIGHT = 15.0
RIM_THICKNESS = 6.0
SPLIT_GAP = 1.5
SCREW_HOLE_DIA = 3.0
SCREW_HOLE_COUNT = 4
CHAMFER_SIZE = 1.0

body = s3d.cylinder("body", OUTER_RADIUS * 2, HUB_HEIGHT)
flange = s3d.at(s3d.box("flange", RIM_THICKNESS * 2, RIM_HEIGHT, HUB_HEIGHT), y=OUTER_RADIUS - RIM_HEIGHT / 2)
s3d.join(body, flange)
s3d.cut(body, s3d.at(s3d.box("split cutter", OUTER_RADIUS + RIM_THICKNESS * 2, SPLIT_GAP, HUB_HEIGHT + 2), x=(OUTER_RADIUS + RIM_THICKNESS * 2) / 2, z=-1))
s3d.hole(body, (INNER_RADIUS - 2) * 2)
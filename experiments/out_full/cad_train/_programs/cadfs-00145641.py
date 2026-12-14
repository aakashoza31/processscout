import sand3d as s3d

OUTER_WIDTH = 400
OUTER_HEIGHT = 600
OUTER_DEPTH = 500
WALL_OFFSET = 18
INNER_WIDTH = OUTER_WIDTH - WALL_OFFSET * 2
INNER_HEIGHT = OUTER_HEIGHT - WALL_OFFSET * 2
INNER_DEPTH = OUTER_DEPTH - WALL_OFFSET
RIB_HEIGHT = 10
RIB_DEPTH = 10

body = s3d.box("Body", OUTER_WIDTH, OUTER_HEIGHT, OUTER_DEPTH)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(INNER_WIDTH, INNER_HEIGHT), INNER_DEPTH), z=WALL_OFFSET)
s3d.cut(body, cavity)

rib_span = OUTER_DEPTH - WALL_OFFSET
right_ribs = s3d.at(s3d.box("RightRibs", RIB_DEPTH, RIB_HEIGHT, rib_span), x=OUTER_WIDTH / 2 + RIB_DEPTH / 2, y=-141 + RIB_HEIGHT / 2, z=WALL_OFFSET / 2)
right_ribs = s3d.at(right_ribs, on=s3d.grid(1, 3, 0, 141))
left_ribs = s3d.at(s3d.box("LeftRibs", RIB_DEPTH, RIB_HEIGHT, rib_span), x=-OUTER_WIDTH / 2 - RIB_DEPTH / 2, y=-141 - RIB_HEIGHT / 2, z=WALL_OFFSET / 2)
left_ribs = s3d.at(left_ribs, on=s3d.grid(1, 3, 0, 141))
s3d.join(body, right_ribs, left_ribs)
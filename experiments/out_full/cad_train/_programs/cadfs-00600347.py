import sand3d as s3d

OUTER_WIDTH = 585.0
OUTER_HEIGHT = 975.0
RAIL_WIDTH = 90.0
DEPTH = 75.0

inner_width = OUTER_WIDTH - 2 * RAIL_WIDTH
inner_height = OUTER_HEIGHT - 2 * RAIL_WIDTH
outer = s3d.rect(OUTER_WIDTH, OUTER_HEIGHT)
opening = s3d.rect(inner_width, inner_height)
frame = s3d.extrude("ParametricFrame", outer, DEPTH)
s3d.cut(frame, s3d.extrude("opening", opening, DEPTH))
s3d.at(frame, z=0)

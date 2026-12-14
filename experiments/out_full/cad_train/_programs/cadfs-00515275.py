import sand3d as s3d

OUTER_HALF_WIDTH = 50.8
OUTER_CORNER_RADIUS = 7.14
INNER_HALF_WIDTH = 46.0375
INNER_CORNER_RADIUS = 2.38
TUBE_LENGTH = 615.95
BOTTOM_OFFSET = 25.4
WALL_THICKNESS = OUTER_HALF_WIDTH - INNER_HALF_WIDTH
ROUND_HOLE_RADIUS = 7.9375
HEX_HOLE_RADIUS = 4.8895

outer = s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH, r=OUTER_CORNER_RADIUS)
inner = s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH, r=INNER_CORNER_RADIUS)
tube = s3d.extrude("rounded_square_tube", outer, TUBE_LENGTH)
tube = s3d.cut(tube, s3d.extrude("inner_opening", inner, TUBE_LENGTH))
tube = s3d.at(tube, z=BOTTOM_OFFSET)
s3d.hole(tube, 2 * ROUND_HOLE_RADIUS, on=[s3d.Frame((OUTER_HALF_WIDTH, 0, BOTTOM_OFFSET + 76.2), (1, 0, 0)), s3d.Frame((OUTER_HALF_WIDTH, 0, BOTTOM_OFFSET + 533.4), (1, 0, 0))])
hex_profile = s3d.polygon(6, 2 * HEX_HOLE_RADIUS)
hex_frames = [s3d.Frame((0, -OUTER_HALF_WIDTH, BOTTOM_OFFSET + 50.8), (0, 1, 0), (0, 0, 1)), s3d.Frame((0, -OUTER_HALF_WIDTH, BOTTOM_OFFSET + 209.55), (0, 1, 0), (0, 0, 1)), s3d.Frame((0, -OUTER_HALF_WIDTH, BOTTOM_OFFSET + 463.55), (0, 1, 0), (0, 0, 1))]
hex_tools = s3d.at(s3d.extrude("hex_cut", hex_profile, WALL_THICKNESS * 3), on=hex_frames)
s3d.cut(tube, hex_tools)

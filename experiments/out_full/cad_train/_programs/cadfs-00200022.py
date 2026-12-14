import sand3d as s3d

HALF_WIDTH = 15
HALF_LENGTH = 25
THICKNESS = 17
CORNER_RADIUS = 5
TUNNEL_RADIUS = 11.5
HOLE_DIAMETER = 5
HOLE_OFFSET = 19

WIDTH = 2 * HALF_WIDTH
LENGTH = 2 * HALF_LENGTH

part = s3d.extrude("Part", s3d.rect(WIDTH, LENGTH), THICKNESS)
s3d.fillet(part, CORNER_RADIUS, edges="all")
s3d.hole(part, 2 * TUNNEL_RADIUS, depth=WIDTH + 2 * CORNER_RADIUS, on=s3d.Frame((0, 0, THICKNESS / 2), normal=(1, 0, 0)))
s3d.hole(part, HOLE_DIAMETER, on=[(0, -HOLE_OFFSET), (0, HOLE_OFFSET)])
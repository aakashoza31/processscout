import sand3d as s3d

HEX_RADIUS = 30
HEX_HEIGHT = 40
WALL_THICKNESS = 3
CENTRAL_HOLE_RADIUS = 6
POCKET_LENGTH = 30
POCKET_WIDTH = 20
POCKET_DEPTH = 5
CHAMFER_SIZE = 0.5
BOLT_HOLE_DIAMETER = 4
BOLT_HOLE_OFFSET = 15

part = s3d.extrude("HexShellPart", s3d.polygon(6, HEX_RADIUS), HEX_HEIGHT)
inner = s3d.at(s3d.extrude("HollowCutter", s3d.polygon(6, HEX_RADIUS - WALL_THICKNESS), HEX_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, inner)
s3d.hole(part, BOLT_HOLE_DIAMETER, on=s3d.ring(6, HEX_RADIUS - BOLT_HOLE_OFFSET), depth=HEX_HEIGHT + 2 * WALL_THICKNESS)
s3d.hole(part, CENTRAL_HOLE_RADIUS * 2, depth=HEX_HEIGHT + 2 * WALL_THICKNESS)
s3d.chamfer(part, CHAMFER_SIZE, angle=30)
s3d.pocket(part, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH + WALL_THICKNESS + 2, on=part.face("top"))
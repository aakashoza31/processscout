import sand3d as s3d

BASE_LENGTH = 90.0
BASE_WIDTH = 90.0
BASE_THICKNESS = 6.0
CORNER_CHAMFER = 2.0
HEX_OUTER_RADIUS = 40.0
HEX_INNER_RADIUS = 35.0
HEX_FRAME_HEIGHT = 12.0
HOLE_DIAMETER = 4.0
HOLES_PER_SIDE = 3

part = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CORNER_CHAMFER), BASE_THICKNESS)
outer = s3d.at(s3d.extrude("outer_hex", s3d.polygon(6, HEX_OUTER_RADIUS), HEX_FRAME_HEIGHT), z=BASE_THICKNESS)
inner = s3d.at(s3d.extrude("inner_hex_tool", s3d.polygon(6, HEX_INNER_RADIUS), HEX_FRAME_HEIGHT), z=BASE_THICKNESS)
s3d.join(part, outer)
s3d.cut(part, inner)
hole_frames = s3d.ring(6, HEX_OUTER_RADIUS * 0.866, start=15) + s3d.ring(6, HEX_OUTER_RADIUS * 0.866, start=30) + s3d.ring(6, HEX_OUTER_RADIUS * 0.866, start=45)
s3d.hole(part, HOLE_DIAMETER, on=hole_frames)
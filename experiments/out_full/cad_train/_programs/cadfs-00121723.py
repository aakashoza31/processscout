import sand3d as s3d

OUTER_SIZE = 240
FRAME_WIDTH = 16
WOOD_THICKNESS = 3
CORNER_HOLE_SIZE = 6
CORNER_HOLE_OFFSET = 3

inner_size = OUTER_SIZE - 2 * FRAME_WIDTH
hole_center_offset = OUTER_SIZE / 2 - CORNER_HOLE_OFFSET - CORNER_HOLE_SIZE / 2

frame = s3d.extrude("frame", s3d.rect(OUTER_SIZE, OUTER_SIZE), WOOD_THICKNESS)
s3d.cut(frame, s3d.extrude("opening", s3d.rect(inner_size, inner_size), WOOD_THICKNESS * 3, both=True))
holes = s3d.extrude("corner holes", s3d.rect(CORNER_HOLE_SIZE, CORNER_HOLE_SIZE), WOOD_THICKNESS * 3, both=True)
s3d.cut(frame, s3d.at(holes, on=s3d.grid(2, 2, 2 * hole_center_offset, 2 * hole_center_offset)))
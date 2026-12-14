import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICK = 5.0
FRAME_OUTER_RADIUS = 25.0
FRAME_INNER_RADIUS = 20.0
FRAME_HEIGHT = 8.0

overlap = min(BASE_THICK, FRAME_HEIGHT) * 0.01
ring_depth = FRAME_HEIGHT + overlap
ring_bottom = BASE_THICK - overlap

plate = s3d.box("Plate", BASE_LENGTH, BASE_WIDTH, BASE_THICK)
outer = s3d.cylinder("frame outer", 2 * FRAME_OUTER_RADIUS, ring_depth)
inner = s3d.cylinder("frame opening", 2 * FRAME_INNER_RADIUS, ring_depth)
frame = s3d.cut(outer, inner)
frame = s3d.at(frame, z=ring_bottom)
plate = s3d.join(plate, frame)
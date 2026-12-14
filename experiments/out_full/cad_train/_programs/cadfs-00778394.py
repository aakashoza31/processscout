import sand3d as s3d

OUTER_RADIUS = 49.25
INNER_RADIUS = 48.5
WALL_HEIGHT = 25.4
BOTTOM_THICKNESS = 2.0
SEGMENT_COUNT = 128

cup = s3d.extrude("cup", s3d.polygon(SEGMENT_COUNT, OUTER_RADIUS * 2), WALL_HEIGHT)
bore = s3d.extrude("bore", s3d.polygon(SEGMENT_COUNT, INNER_RADIUS * 2), WALL_HEIGHT)
s3d.cut(cup, bore)
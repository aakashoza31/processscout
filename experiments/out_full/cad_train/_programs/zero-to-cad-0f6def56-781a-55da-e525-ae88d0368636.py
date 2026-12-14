import sand3d as s3d

OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
HEIGHT = 40.0
BEARING_CAVITY_RADIUS = 10.0
BEARING_CAVITY_DEPTH = 15.0
TOP_TEXTURE_HEIGHT = 2.0
TEXTURE_FEATURE_RADIUS = 3.0
TEXTURE_FEATURE_COUNT = 8
CHAMFER_DIST = 0.5
SIDE_HOLE_DIAMETER = 4.0
SIDE_HOLE_OFFSET = OUTER_RADIUS - WALL_THICKNESS / 2

housing = s3d.tube("Housing", OUTER_RADIUS * 2, (OUTER_RADIUS - WALL_THICKNESS) * 2, HEIGHT)

features = s3d.at(
    s3d.cylinder("Texture feature", TEXTURE_FEATURE_RADIUS * 2, TOP_TEXTURE_HEIGHT),
    on=s3d.ring(TEXTURE_FEATURE_COUNT, SIDE_HOLE_OFFSET),
    z=HEIGHT,
)
s3d.join(housing, features)

side_tool = s3d.at(
    s3d.cylinder("Side hole cutter", SIDE_HOLE_DIAMETER, WALL_THICKNESS * 2),
    on=s3d.Frame((0, SIDE_HOLE_OFFSET, HEIGHT / 2), normal=(1, 0, 0)),
)
s3d.cut(housing, side_tool)

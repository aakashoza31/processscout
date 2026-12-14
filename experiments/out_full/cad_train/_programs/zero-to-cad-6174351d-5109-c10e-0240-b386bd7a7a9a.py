import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 30.0
CHANNEL_WIDTH = 12.0
WALL_THICKNESS = 1.5
OUTER_CHAMFER = 3.0
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 10.0
HOLE_COUNT_X = 4
HOLE_COUNT_Y = 2
EDGE_CHAMFER = 0.8

outer = s3d.extrude("channel", s3d.poly([
    (-40.0, -15.0), (40.0, -15.0), (40.0, 12.0),
    (37.0, 15.0), (-40.0, 15.0),
]), CHANNEL_WIDTH)
inner = s3d.extrude("cavity", s3d.poly([
    (-38.5, -13.5), (38.5, -13.5), (38.5, 10.5),
    (35.5, 13.5), (-38.5, 13.5),
]), CHANNEL_WIDTH - 2 * WALL_THICKNESS)
inner = s3d.at(inner, z=WALL_THICKNESS)
s3d.cut(outer, inner)
frames = s3d.grid(HOLE_COUNT_X, HOLE_COUNT_Y, HOLE_SPACING_X, HOLE_SPACING_Y,
    on=s3d.Frame(origin=(-40.0, -9.0, 15.0), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(outer, HOLE_DIAMETER, on=frames)

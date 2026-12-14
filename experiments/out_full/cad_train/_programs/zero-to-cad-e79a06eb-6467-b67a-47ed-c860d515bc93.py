import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 40.0
EXTENSION_WIDTH = 20.0
EXTENSION_HEIGHT = 15.0
CHANNEL_DEPTH = 60.0
WALL_THICKNESS = 1.5
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
NUM_HOLES = 5

outer = s3d.poly([(-40, -20), (40, -20), (40, -7.5), (60, -7.5), (60, 7.5), (40, 7.5), (40, 20), (-40, 20)], chamfer=CHAMFER_DISTANCE)
channel = s3d.extrude("Channel", outer, CHANNEL_DEPTH)
inner = s3d.poly([(-38.5, -18.5), (38.5, -18.5), (38.5, -9), (58.5, -9), (58.5, 9), (38.5, 9), (38.5, 18.5), (-38.5, 18.5)], chamfer=CHAMFER_DISTANCE)
cavity = s3d.extrude("Cavity", inner, CHANNEL_DEPTH - 2 * WALL_THICKNESS, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.cut(channel, cavity)
s3d.hole(channel, HOLE_DIAMETER, depth=CHANNEL_DEPTH, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING))
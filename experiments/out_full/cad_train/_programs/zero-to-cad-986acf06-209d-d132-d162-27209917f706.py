import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 1.2
CHANNEL_WIDTH = 15.0
INNER_NOTCH_WIDTH = 10.0
INNER_NOTCH_DEPTH = 5.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 6.0
RIB_SPACING = 20.0
RIB_COUNT = 3
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
HOLE_COUNT = 4
CHAMFER_SIZE = 0.5

body = s3d.extrude("Channel", s3d.poly([(-40, -15), (40, -15), (40, 15), (30, 15), (30, 10), (20, 10), (20, 15), (-40, 15)]), CHANNEL_WIDTH)
cavity = s3d.at(s3d.extrude("Cavity", s3d.poly([(-38.8, -13.8), (38.8, -13.8), (38.8, 13.8), (28.8, 13.8), (28.8, 12.0), (21.2, 12.0), (21.2, 13.8), (-38.8, 13.8)]), CHANNEL_WIDTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
ribs = [s3d.at(s3d.box("Rib", RIB_THICKNESS, 2 * WALL_THICKNESS, RIB_HEIGHT), x=x, y=15 + WALL_THICKNESS, z=(CHANNEL_WIDTH - RIB_HEIGHT) / 2) for x in (-30, -10, 10)]
s3d.join(body, ribs)
hole_frames = [s3d.Frame((40, y, CHANNEL_WIDTH / 2), normal=(1, 0, 0), up=(0, 0, 1)) for y in (-6, 6)]
s3d.hole(body, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)

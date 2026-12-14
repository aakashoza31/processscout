import sand3d as s3d

OUTER_WIDTH = 20.0
OUTER_HEIGHT = 12.0
TAB_WIDTH = 6.0
TAB_HEIGHT = 3.0
CHANNEL_LENGTH = 80.0
WALL_THICKNESS = 0.8
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 2.0
HOLE_COUNT = 4
EDGE_CLEARANCE = 5.0

hole_spacing = (CHANNEL_LENGTH - 2 * EDGE_CLEARANCE) / (HOLE_COUNT - 1)
outer = s3d.extrude("Channel", s3d.poly([(-13, -7.5), (7, -7.5), (7, 4.5), (13, 4.5), (13, 7.5), (-13, 7.5), (-13, 4.5)]), CHANNEL_LENGTH)
s3d.chamfer(outer, CHAMFER_SIZE, angle=30)
cavity = s3d.extrude("Cavity", s3d.poly([(-12.2, -6.7), (6.2, -6.7), (6.2, 3.7), (12.2, 3.7), (12.2, 6.7), (-12.2, 6.7), (-12.2, 3.7)]), CHANNEL_LENGTH - 2 * WALL_THICKNESS)
s3d.at(cavity, x=0, y=0, z=WALL_THICKNESS)
s3d.cut(outer, cavity)
hole_frames = [s3d.Frame((6.2, -1.5, EDGE_CLEARANCE + i * hole_spacing), normal=(1, 0, 0), up=(0, 0, 1)) for i in range(HOLE_COUNT)]
s3d.hole(outer, HOLE_DIAMETER, on=hole_frames)

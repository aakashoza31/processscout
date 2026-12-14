import sand3d as s3d

OUTER_LENGTH = 100.0
OUTER_WIDTH = 20.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
SCREW_HOLE_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = WALL_THICKNESS + 0.5
CHAMFER_SIZE = 0.1
RIB_THICKNESS = 1.0

inner_length = OUTER_LENGTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
rib_width = OUTER_WIDTH - 2 * WALL_THICKNESS
rib_center_y = -OUTER_HEIGHT / 2 + WALL_THICKNESS + RIB_THICKNESS / 2

channel = s3d.box("channel", OUTER_LENGTH, OUTER_HEIGHT, OUTER_WIDTH)
cavity = s3d.box("cavity", inner_length, inner_height, OUTER_WIDTH + 0.01)
s3d.at(cavity, z=0)
s3d.cut(channel, cavity)
rib = s3d.box("rib", rib_width, RIB_THICKNESS, OUTER_WIDTH)
s3d.at(rib, y=rib_center_y)
s3d.join(channel, rib)
ends = [s3d.Frame((OUTER_LENGTH / 2, 0, OUTER_WIDTH / 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((-OUTER_LENGTH / 2, 0, OUTER_WIDTH / 2), normal=(-1, 0, 0), up=(0, 0, 1))]
s3d.hole(channel, SCREW_HOLE_DIAMETER, on=ends, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.chamfer(channel, CHAMFER_SIZE, angle=89.9)

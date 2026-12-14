import sand3d as s3d

CHANNEL_WIDTH = 80.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 4.0
BASE_LENGTH = 100.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 6.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 6
HOLE_SPACING = 12.0
EDGE_MARGIN = 10.0
CHAMFER_SIZE = 1.0

inner_width = CHANNEL_WIDTH - 2 * WALL_THICKNESS
inner_height = CHANNEL_HEIGHT - WALL_THICKNESS
rib_y = -CHANNEL_HEIGHT / 2 + WALL_THICKNESS + RIB_HEIGHT / 2
hole_center_y = -CHANNEL_HEIGHT / 2 + WALL_THICKNESS / 2

channel = s3d.extrude("channel", s3d.rect(CHANNEL_WIDTH, CHANNEL_HEIGHT), BASE_LENGTH)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(inner_width, inner_height), BASE_LENGTH + 2), y=WALL_THICKNESS / 2, z=-1)
s3d.cut(channel, cavity)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), BASE_LENGTH), y=rib_y)
s3d.join(channel, rib)
hole_tool = s3d.at(s3d.cylinder("hole tool", HOLE_CUT_LENGTH if False else CHANNEL_WIDTH + 2, HOLE_DIAMETER), y=hole_center_y, z=EDGE_MARGIN, ry=90)
s3d.cut(channel, s3d.at(hole_tool, on=s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING).turn(rx=90)))
s3d.chamfer(channel, CHAMFER_SIZE, angle=30)

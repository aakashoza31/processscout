import sand3d as s3d

HANDLE_LENGTH = 80.0
OUTER_DIAMETER = 40.0
WALL_THICKNESS = 4.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 10.0
RIB_SPACING = 15.0
RIB_MARGIN = 8.0
KNURL_WIDTH = 3.0
KNURL_DEPTH = 5.0
KNURL_HEIGHT = 1.5
KNURL_ROWS = 4
KNURL_PER_ROW = 12
VENT_HOLE_DIAMETER = 4.0
VENT_HOLE_COUNT = 3

OUTER_RADIUS = OUTER_DIAMETER / 2.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
ROW_SPACING = HANDLE_LENGTH / (KNURL_ROWS + 1)
SHELL_INNER_LENGTH = HANDLE_LENGTH - 2.0 * WALL_THICKNESS
VENT_CUTTER_LENGTH = WALL_THICKNESS * 2

body = s3d.cylinder("Handle", OUTER_DIAMETER, HANDLE_LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity cutter", INNER_RADIUS * 2, SHELL_INNER_LENGTH), z=WALL_THICKNESS)
s3d.cut(body, cavity)
rib = s3d.at(s3d.cylinder("Internal rib", RIB_HEIGHT, HANDLE_LENGTH), x=INNER_RADIUS - RIB_HEIGHT / 2.0, z=HANDLE_LENGTH / 2.0)
s3d.join(body, rib)

def knurl_row(z):
    tool = s3d.at(s3d.box("Knurl", KNURL_WIDTH, KNURL_DEPTH, KNURL_HEIGHT), z=z)
    s3d.join(body, s3d.at(tool, on=s3d.ring(KNURL_PER_ROW, OUTER_RADIUS + KNURL_HEIGHT / 2.0)))

knurl_row(8.0)
knurl_row(24.0)
knurl_row(40.0)
knurl_row(56.0)

vent = s3d.at(s3d.cylinder("Vent cutter", VENT_HOLE_DIAMETER, VENT_CUTTER_LENGTH), ry=90)
s3d.cut(body, s3d.at(vent, on=s3d.ring(VENT_HOLE_COUNT, INNER_RADIUS).move(z=HANDLE_LENGTH / 2.0)))
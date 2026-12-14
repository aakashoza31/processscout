import sand3d as s3d

OUTER_DIAMETER = 80.0
HOUSING_LENGTH = 80.0
WALL_THICKNESS = 8.0
RELIEF_FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 15.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_SPACING = 20.0
HEX_RADIUS = 8.0
HEX_DEPTH = 6.0
INSERT_DIAMETER = 15.0
INSERT_LENGTH = 20.0
INSERT_OFFSET = 5.0

body = s3d.cylinder("Housing", OUTER_DIAMETER, HOUSING_LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HOUSING_LENGTH - 10.0), z=5.0)
s3d.cut(body, cavity)
s3d.soften(body, RELIEF_FILLET_RADIUS, angle=30)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=[(0, MOUNT_HOLE_OFFSET), (0, HOUSING_LENGTH - MOUNT_HOLE_OFFSET)])
hex_boss = s3d.at(s3d.extrude("Hex boss", s3d.polygon(6, HEX_RADIUS), HEX_DEPTH), z=HOUSING_LENGTH)
s3d.join(body, hex_boss)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_SPACING, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING), z=HOUSING_LENGTH)
s3d.join(body, ribs)
insert = s3d.at(s3d.cylinder("Insert", INSERT_DIAMETER, INSERT_LENGTH), z=HOUSING_LENGTH - INSERT_OFFSET - INSERT_LENGTH)
s3d.join(body, insert)
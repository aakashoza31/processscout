import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CHAMFER_SIZE = 0.5
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 3.0
INSERT_OFFSET = 10.0
INSERT_DIAMETER = 8.0
INSERT_HEIGHT = 12.0
KNURL_HEIGHT = 2.0
KNURL_RIB_WIDTH = 0.8
KNURL_RIB_COUNT = 6
MOUNT_HOLE_DIAMETER = 3.0
RIB_WIDTH = 5.0
RIB_SPACING = 12.0
RIB_HEIGHT = PLATE_THICKNESS / 2.0

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS), z=RIB_HEIGHT / 2)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("top"))
insert = s3d.tube("insert", INSERT_DIAMETER + 2 * KNURL_HEIGHT, INSERT_DIAMETER, INSERT_HEIGHT)
ix = PLATE_LENGTH / 2 - INSERT_OFFSET
iy = PLATE_WIDTH / 2 - INSERT_OFFSET
frames = [s3d.Frame((ix, iy, RIB_HEIGHT / 2)), s3d.Frame((-ix, iy, RIB_HEIGHT / 2)), s3d.Frame((ix, -iy, RIB_HEIGHT / 2)), s3d.Frame((-ix, -iy, RIB_HEIGHT / 2))]
s3d.join(plate, s3d.at(insert, on=frames))
ribs = s3d.at(s3d.box("rib", PLATE_LENGTH - 2 * INSERT_OFFSET, RIB_WIDTH, RIB_HEIGHT), on=[s3d.Frame((0, -PLATE_WIDTH / 2 + INSERT_OFFSET + RIB_SPACING / 2, 0)), s3d.Frame((0, -PLATE_WIDTH / 2 + INSERT_OFFSET + 1.5 * RIB_SPACING, 0)), s3d.Frame((0, -PLATE_WIDTH / 2 + INSERT_OFFSET + 2.5 * RIB_SPACING, 0))])
s3d.join(plate, ribs)

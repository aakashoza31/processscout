import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
OPENING_LENGTH = 40.0
OPENING_WIDTH = 30.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 5.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
opening = s3d.extrude("opening tool", s3d.rect(OPENING_LENGTH, OPENING_WIDTH, chamfer=CHAMFER_DISTANCE), 3 * PLATE_THICKNESS, on=s3d.Frame((0, 0, -PLATE_THICKNESS)))
s3d.cut(plate, opening)

side_length = PLATE_WIDTH - 2 * RIB_OFFSET
front_length = PLATE_LENGTH - 2 * RIB_OFFSET
side_ribs = s3d.at(s3d.extrude("side ribs", s3d.rect(RIB_WIDTH, side_length), RIB_HEIGHT), on=s3d.grid(2, 1, PLATE_LENGTH - 2 * (RIB_OFFSET + RIB_WIDTH / 2)), z=PLATE_THICKNESS)
front_ribs = s3d.at(s3d.extrude("front ribs", s3d.rect(front_length, RIB_WIDTH), RIB_HEIGHT), on=s3d.grid(1, 2, 0, PLATE_WIDTH - 2 * (RIB_OFFSET + RIB_WIDTH / 2)), z=PLATE_THICKNESS)
s3d.join(plate, side_ribs, front_ribs)
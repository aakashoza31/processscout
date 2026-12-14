import sand3d as s3d
import math

COVER_WIDTH = 80.0
COVER_HEIGHT = 60.0
COVER_THICKNESS = 5.0
OUTER_SLOPE_ANGLE = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_SPACING = 10.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING_X = 50.0
MOUNT_HOLE_SPACING_Y = 30.0
CHAMFER_DISTANCE = 0.5

TOP_WIDTH = COVER_WIDTH - 2 * COVER_THICKNESS * math.tan(math.radians(OUTER_SLOPE_ANGLE))
TOP_HEIGHT = COVER_HEIGHT - 2 * COVER_THICKNESS * math.tan(math.radians(OUTER_SLOPE_ANGLE))
base_plate = s3d.extrude("base_plate", s3d.rect(COVER_WIDTH, COVER_HEIGHT), COVER_THICKNESS, taper=OUTER_SLOPE_ANGLE)
s3d.chamfer(base_plate, CHAMFER_DISTANCE)
vertical_ribs = s3d.at(s3d.box("vertical_rib", RIB_THICKNESS, COVER_HEIGHT - 2 * RIB_SPACING, RIB_HEIGHT), on=s3d.grid(3, 1, 2 * RIB_SPACING).move(x=-RIB_SPACING), z=COVER_THICKNESS)
horizontal_ribs = s3d.at(s3d.box("horizontal_rib", COVER_WIDTH - 2 * RIB_SPACING, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(1, 2, 0, 2 * RIB_SPACING).move(y=-RIB_SPACING), z=COVER_THICKNESS)
s3d.join(base_plate, vertical_ribs, horizontal_ribs)
s3d.hole(base_plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
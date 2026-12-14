import sand3d as s3d
import math

OUTER_SIDE = 280.0
PLATE_THICKNESS = 25.0
HOLE_HALF_SIDE = 40.5
HOLE_CHAMFER_COORDINATE = 24.94
POCKET_DEPTH = 2.5
BOTTOM_RECESS_DEPTH = 5.6
BOTTOM_RECESS_SIDE = 87.6
NOTCH_INNER = 35.0
NOTCH_OUTER = 46.0
NOTCH_NEAR = 16.75
NOTCH_FAR = 23.25

plate = s3d.box("Plate", OUTER_SIDE, OUTER_SIDE, PLATE_THICKNESS)
opening_profile = s3d.poly([
    (-HOLE_CHAMFER_COORDINATE, -HOLE_HALF_SIDE),
    (HOLE_CHAMFER_COORDINATE, -HOLE_HALF_SIDE),
    (HOLE_HALF_SIDE, -HOLE_CHAMFER_COORDINATE),
    (HOLE_HALF_SIDE, HOLE_CHAMFER_COORDINATE),
    (HOLE_CHAMFER_COORDINATE, HOLE_HALF_SIDE),
    (-HOLE_CHAMFER_COORDINATE, HOLE_HALF_SIDE),
    (-HOLE_HALF_SIDE, HOLE_CHAMFER_COORDINATE),
    (-HOLE_HALF_SIDE, -HOLE_CHAMFER_COORDINATE),
])
opening_tool = s3d.at(s3d.extrude("Central opening tool", opening_profile, PLATE_THICKNESS + 2), z=-1)
s3d.cut(plate, opening_tool)

notch_width = NOTCH_OUTER - NOTCH_INNER
notch_height = NOTCH_FAR - NOTCH_NEAR
notch_radius = math.sqrt(((NOTCH_INNER + NOTCH_OUTER) / 2) ** 2 + ((NOTCH_NEAR + NOTCH_FAR) / 2) ** 2)
notch_start = 180 - math.degrees(math.atan(((NOTCH_NEAR + NOTCH_FAR) / 2) / ((NOTCH_INNER + NOTCH_OUTER) / 2)))
notch_tool = s3d.at(s3d.extrude("Notch tool", s3d.rect(notch_width, notch_height), POCKET_DEPTH), on=s3d.ring(4, notch_radius, start=notch_start), z=PLATE_THICKNESS - POCKET_DEPTH)
s3d.cut(plate, notch_tool)

bottom_tool = s3d.box("Underside recess tool", BOTTOM_RECESS_SIDE, BOTTOM_RECESS_SIDE, BOTTOM_RECESS_DEPTH)
s3d.cut(plate, bottom_tool)
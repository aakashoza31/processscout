import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
CYLINDER_HEIGHT = 50.0
KEYHOLE_WIDTH = 20.0
KEYHOLE_HEIGHT = 30.0
KEYHOLE_DEPTH = 3.0
KEYHOLE_CIRCLE_DIA = 15.0
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
part = s3d.cylinder("cup", OUTER_DIAMETER, CYLINDER_HEIGHT)
inside = s3d.at(s3d.cylinder("inside", 2 * inner_radius, CYLINDER_HEIGHT + WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, inside)

rect_recess = s3d.at(s3d.box("keyhole rectangle tool", WALL_THICKNESS + KEYHOLE_DEPTH, KEYHOLE_WIDTH, KEYHOLE_HEIGHT), x=outer_radius - KEYHOLE_DEPTH + (WALL_THICKNESS + KEYHOLE_DEPTH) / 2, z=CYLINDER_HEIGHT / 2)
s3d.cut(part, rect_recess)
round_recess = s3d.at(s3d.cylinder("keyhole circular tool", KEYHOLE_CIRCLE_DIA, WALL_THICKNESS + KEYHOLE_DEPTH), x=outer_radius - 2 * KEYHOLE_DEPTH - (WALL_THICKNESS + KEYHOLE_DEPTH) / 2, z=CYLINDER_HEIGHT / 2, ry=90)
s3d.cut(part, round_recess)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
s3d.soften(part, FILLET_RADIUS, angle=45)

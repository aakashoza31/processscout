import sand3d as s3d
import math

CYLINDER1_RADIUS = 30.0
CYLINDER1_HEIGHT = 60.0
CYLINDER2_RADIUS = 25.0
CYLINDER2_HEIGHT = 60.0
INTERSECT_ANGLE_DEG = 45.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 20.0
TOTAL_HOLE_DEPTH = 150.0

angle = math.radians(INTERSECT_ANGLE_DEG)
y_shift = (CYLINDER2_HEIGHT / 2 * math.sin(angle) + CYLINDER2_RADIUS * math.cos(angle) - CYLINDER1_RADIUS) / 2
z_shift = CYLINDER2_RADIUS * math.sin(angle)
cyl1 = s3d.at(s3d.cylinder("cylinder1", CYLINDER1_RADIUS * 2, CYLINDER1_HEIGHT), y=y_shift, z=z_shift)
cyl2 = s3d.extrude("cylinder2", s3d.circle(CYLINDER2_RADIUS * 2), CYLINDER2_HEIGHT, both=True)
cyl2 = s3d.at(cyl2, y=y_shift - math.sin(angle) * CYLINDER2_HEIGHT / 2, z=z_shift + math.cos(angle) * CYLINDER2_HEIGHT / 2, rx=INTERSECT_ANGLE_DEG)
s3d.join(cyl1, cyl2)
s3d.hole(cyl1, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING).move(y=y_shift) )
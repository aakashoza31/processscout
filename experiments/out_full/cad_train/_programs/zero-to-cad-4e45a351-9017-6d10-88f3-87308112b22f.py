import sand3d as s3d
import math

LEVER_THICKNESS = 5
ARM_WIDTH = 12
STRAIGHT_LENGTH1 = 30
STRAIGHT_LENGTH2 = 30
ARC_RADIUS = 20
FILLET_RADIUS = 2
BEARING_HOLE_DIA = 8
BEARING_COUNTERBORE_DIA = 12
BEARING_COUNTERBORE_DEPTH = 4
MOUNT_HOLE_DIA = 4
POCKET_DEPTH = LEVER_THICKNESS / 2

# Outline coordinates are source points shifted by the bounding-box centre.
profile = s3d.poly([
    (-27.07, -22.93),
    (2.93, -22.93),
    s3d.arc(center=(12.93, -12.93), r=10 * math.sqrt(2), start=-135, end=45),
    (22.93, -2.93),
    (22.93, 27.07),
    (-27.07, 27.07),
])
lever = s3d.extrude("lever", profile, LEVER_THICKNESS)
s3d.chamfer(lever, FILLET_RADIUS / 2, edges="all")
# Bearing centre is the specified 45-degree point on the source arc, centred on the box.
bearing_center = (17.08, -8.79)
s3d.hole(lever, BEARING_HOLE_DIA, on=[bearing_center])
s3d.hole(lever, BEARING_HOLE_DIA, on=[bearing_center], cbore=(BEARING_COUNTERBORE_DIA, BEARING_COUNTERBORE_DEPTH))
# Only the positive-y mounting point intersects the source outline.
mounting_center = (-19.57, -14.93)
s3d.hole(lever, MOUNT_HOLE_DIA, on=[mounting_center])
# Rectangular underside pocket centre, in the translated source coordinates.
pocket_center = (-12.07, 12.07)
s3d.pocket(lever, s3d.rect(ARM_WIDTH / 2, STRAIGHT_LENGTH2 / 2), depth=POCKET_DEPTH, on=s3d.Frame((*pocket_center, 0), normal=(0, 0, -1)))
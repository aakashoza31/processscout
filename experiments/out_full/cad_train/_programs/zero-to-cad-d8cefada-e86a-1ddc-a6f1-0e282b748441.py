import sand3d as s3d
import math

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 60.0
OVERALL_THICKNESS = 6.0
DOVETAIL_WIDTH = 30.0
DOVETAIL_DEPTH = 3.0
DOVETAIL_ANGLE = 45.0
ROD_DIAMETER = 12.0
SAFETY_FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0
MOUNT_EDGE_OFFSET = 8.0

plate = s3d.extrude("WallBracket", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, r=SAFETY_FILLET_RADIUS), OVERALL_THICKNESS)
flank = DOVETAIL_DEPTH * math.tan(math.radians(DOVETAIL_ANGLE / 2))
pocket_profile = s3d.poly([(-DOVETAIL_WIDTH / 2, 0), (-DOVETAIL_WIDTH / 2 + flank, -DOVETAIL_DEPTH), (DOVETAIL_WIDTH / 2 - flank, -DOVETAIL_DEPTH), (DOVETAIL_WIDTH / 2, 0)])
s3d.pocket(plate, pocket_profile, depth=DOVETAIL_DEPTH, on=plate.face("top"))
s3d.hole(plate, ROD_DIAMETER)
mount_x = MOUNT_EDGE_OFFSET
mount_frames = [s3d.Frame((mount_x - MOUNT_HOLE_SPACING / 2, 0, OVERALL_THICKNESS / 2), normal=(0, 1, 0)), s3d.Frame((mount_x + MOUNT_HOLE_SPACING / 2, 0, OVERALL_THICKNESS / 2), normal=(0, 1, 0))]
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mount_frames)
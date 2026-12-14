import sand3d as s3d
import math
CHUTE_LENGTH = 80.0
CROSS_WIDTH = 40.0
CROSS_HEIGHT = 30.0
REAR_FILLET_RADIUS = 5.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 30.0
ARC_CENTER_Y = CROSS_WIDTH / 2
ARC_CENTER_Z = CROSS_HEIGHT - REAR_FILLET_RADIUS / 2
ARC_RADIUS = math.hypot(CROSS_WIDTH / 2, REAR_FILLET_RADIUS / 2)
profile = s3d.poly([(0, 0), (CROSS_WIDTH, 0), (CROSS_WIDTH, CROSS_HEIGHT - REAR_FILLET_RADIUS), s3d.arc(center=(ARC_CENTER_Y, ARC_CENTER_Z), r=ARC_RADIUS, start=-math.degrees(math.atan2(REAR_FILLET_RADIUS / 2, CROSS_WIDTH / 2)), end=180 + math.degrees(math.atan2(REAR_FILLET_RADIUS / 2, CROSS_WIDTH / 2)))])
chute = s3d.extrude("Chute", profile, CHUTE_LENGTH)
chute = s3d.at(chute, on=s3d.Frame(origin=(-CHUTE_LENGTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))
chute = s3d.at(chute, y=-CROSS_WIDTH / 2)
s3d.hole(chute, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(z=CROSS_HEIGHT - REAR_FILLET_RADIUS).turn(rx=90))
import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 70.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_FILLET_RADIUS = 1.0
HOLE_DIAMETER = 6.0
MOUNT_BASE_WIDTH = 30.0
MOUNT_BASE_LENGTH = 40.0
MOUNT_BASE_THICKNESS = 6.0
NOTCH_WIDTH = 12.0
NOTCH_DEPTH = 3.0
EDGE_FILLET_RADIUS = 2.0

edge_angle = math.degrees(math.atan2(PLATE_HEIGHT, PLATE_WIDTH / 2))
rib_length = math.hypot(PLATE_WIDTH / 2, PLATE_HEIGHT)
right_edge_angle = 180 - edge_angle
plate = s3d.extrude("plate", s3d.poly([(-PLATE_WIDTH / 2, -PLATE_HEIGHT / 2), (PLATE_WIDTH / 2, -PLATE_HEIGHT / 2), (0, PLATE_HEIGHT / 2)]), PLATE_THICKNESS)
s3d.fillet(plate, EDGE_FILLET_RADIUS)
s3d.at(plate, z=MOUNT_BASE_THICKNESS)
notch = s3d.at(s3d.box("front notch", NOTCH_WIDTH, NOTCH_DEPTH, NOTCH_DEPTH), x=0, y=-PLATE_HEIGHT / 2 + NOTCH_DEPTH / 2, z=MOUNT_BASE_THICKNESS + PLATE_THICKNESS - NOTCH_DEPTH)
s3d.cut(plate, notch)
base = s3d.at(s3d.box("mounting base", MOUNT_BASE_WIDTH, MOUNT_BASE_LENGTH, MOUNT_BASE_THICKNESS), x=0, y=PLATE_HEIGHT / 3 - PLATE_HEIGHT / 2, z=0)
s3d.join(plate, base)
left_rib = s3d.at(s3d.extrude("left rib", s3d.rect(RIB_WIDTH, rib_length), RIB_HEIGHT), x=rib_length / 2 * math.cos(math.radians(edge_angle)) - PLATE_WIDTH / 2, y=rib_length / 2 * math.sin(math.radians(edge_angle)) - PLATE_HEIGHT / 2, z=MOUNT_BASE_THICKNESS + PLATE_THICKNESS, rz=edge_angle)
s3d.fillet(left_rib, RIB_FILLET_RADIUS)
right_rib = s3d.at(s3d.extrude("right rib", s3d.rect(RIB_WIDTH, rib_length), RIB_HEIGHT), x=PLATE_WIDTH / 2 - rib_length / 2 * math.cos(math.radians(edge_angle)), y=rib_length / 2 * math.sin(math.radians(edge_angle)) - PLATE_HEIGHT / 2, z=MOUNT_BASE_THICKNESS + PLATE_THICKNESS, rz=right_edge_angle)
s3d.fillet(right_rib, RIB_FILLET_RADIUS)
s3d.join(plate, left_rib, right_rib)
s3d.hole(plate, HOLE_DIAMETER, on=[(-PLATE_WIDTH * 0.20, -PLATE_HEIGHT / 2 + PLATE_HEIGHT * 0.45), (0, -PLATE_HEIGHT / 2 + PLATE_HEIGHT * 0.60), (PLATE_WIDTH * 0.20, -PLATE_HEIGHT / 2 + PLATE_HEIGHT * 0.35)])
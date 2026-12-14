import sand3d as s3d
import math

BODY_LENGTH = 80
BOTTOM_WIDTH = 60
BOTTOM_HEIGHT = 50
TOP_WIDTH = 40
TOP_HEIGHT = 30
THROUGH_HOLE_DIAMETER = 10
CHAMFER_DISTANCE = 2
MOUNT_HOLE_DIAMETER = 5
MOUNT_EDGE_OFFSET = 5
SLOT_WIDTH = 8
SLOT_LENGTH = 30
SLOT_DEPTH = 30

body = s3d.loft("Body",
    s3d.at(s3d.rect(BOTTOM_WIDTH, BOTTOM_HEIGHT), z=0),
    s3d.at(s3d.rect(TOP_WIDTH, TOP_HEIGHT), z=BODY_LENGTH))
s3d.hole(body, THROUGH_HOLE_DIAMETER)
s3d.chamfer(body, CHAMFER_DISTANCE)
mount_x = TOP_WIDTH / 2 - MOUNT_EDGE_OFFSET
mount_y = TOP_HEIGHT / 2 - MOUNT_EDGE_OFFSET
s3d.hole(body, MOUNT_HOLE_DIAMETER,
    on=[(-mount_x, -mount_y), (-mount_x, mount_y), (mount_x, -mount_y), (mount_x, mount_y)])
slope = ((BOTTOM_HEIGHT - TOP_HEIGHT) / 2) / BODY_LENGTH
face_angle = math.degrees(math.atan(slope))
face_center_y = -(BOTTOM_HEIGHT + TOP_HEIGHT) / 4
normal_length = math.sqrt(1 + slope * slope)
outward_y = -1 / normal_length
outward_z = slope / normal_length
slot_tool = s3d.at(s3d.box("SlotCutter", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH + CHAMFER_DISTANCE * 2),
    x=0, y=face_center_y - outward_y * SLOT_DEPTH / 2,
    z=BODY_LENGTH / 2 - outward_z * SLOT_DEPTH / 2, rx=face_angle)
s3d.cut(body, slot_tool)
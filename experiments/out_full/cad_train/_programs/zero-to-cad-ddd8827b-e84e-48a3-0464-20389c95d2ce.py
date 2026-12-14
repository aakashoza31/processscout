import sand3d as s3d
import math

CHANNEL_HEIGHT = 80.0
CHANNEL_BASE = 100.0
WALL_THICKNESS = 1.0
EXTRUSION_LENGTH = 70.0
COUNTERSINK_DIAMETER = 5.0
COUNTERSINK_ANGLE = 60.0
COUNTERSINK_DEPTH = 3.0
CHAMFER_DISTANCE = 0.2
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 30.0

profile = s3d.poly([(-CHANNEL_BASE / 2, 0), (CHANNEL_BASE / 2, 0), (0, CHANNEL_HEIGHT)])
channel = s3d.extrude("Triangular channel", profile, EXTRUSION_LENGTH)
cavity = s3d.at(s3d.extrude("Interior cavity", s3d.offset(profile, -WALL_THICKNESS), EXTRUSION_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(channel, cavity)
s3d.chamfer(channel, CHAMFER_DISTANCE)
slot = s3d.box("Ventilation slot", WALL_THICKNESS * 3, SLOT_WIDTH, SLOT_HEIGHT)
slot = s3d.at(slot, x=-25, y=40, z=EXTRUSION_LENGTH / 2, rz=math.degrees(math.atan2(CHANNEL_HEIGHT, CHANNEL_BASE)))
s3d.cut(channel, slot)
s3d.hole(channel, COUNTERSINK_DIAMETER, on=[(-CHANNEL_BASE / 2, 0), (CHANNEL_BASE / 2, 0), (0, CHANNEL_HEIGHT)], csk=(COUNTERSINK_DEPTH, COUNTERSINK_ANGLE))
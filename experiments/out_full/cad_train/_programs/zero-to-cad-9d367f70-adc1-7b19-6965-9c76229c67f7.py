import sand3d as s3d
import math
L = 80.0
H = 60.0
T = 4.0
SLOT_LEN = 30.0
SLOT_W = 6.0
SLOT_SPACING = 12.0
NUM_SLOTS = 3
CHAMFER = 1.0
ARC_MID_OFFSET = 5.0
ARC_CENTER_X = L / 2 - (H * H - ARC_MID_OFFSET * ARC_MID_OFFSET) / (2 * ARC_MID_OFFSET)
ARC_RADIUS = L / 2 + ARC_MID_OFFSET - ARC_CENTER_X
ARC_ANGLE = math.degrees(math.atan2(H / 2, L / 2 - ARC_CENTER_X))
profile = s3d.poly([(-L / 2, -H / 2), (-L / 2, H / 2), (L / 2, H / 2), s3d.arc(center=(ARC_CENTER_X, 0), r=ARC_RADIUS, start=ARC_ANGLE, end=-ARC_ANGLE)])
shield = s3d.extrude("Shield", profile, T)
slots = s3d.at(s3d.box("Slot cutter", SLOT_LEN, SLOT_W, T / 2 + T), on=s3d.grid(1, NUM_SLOTS, 0, SLOT_SPACING), z=T * 0.75)
s3d.cut(shield, slots)
s3d.chamfer(shield, CHAMFER, edges="top")
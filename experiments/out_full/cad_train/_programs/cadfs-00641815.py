import sand3d as s3d
import math

RADIUS = 30
SLOT_HALF_WIDTH = 9
SLOT_CHORD_HEIGHT = 25
EXTRUSION_LENGTH = 300
EXTRUSION_OFFSET = 25

right_angle = math.degrees(math.atan2(SLOT_CHORD_HEIGHT, SLOT_HALF_WIDTH))
left_angle = 180 - right_angle
profile = s3d.poly([s3d.arc(center=(0, 0), r=RADIUS, start=right_angle - 360, end=left_angle), (-SLOT_HALF_WIDTH, SLOT_CHORD_HEIGHT), (SLOT_HALF_WIDTH, SLOT_CHORD_HEIGHT)])
shape = s3d.extrude("GroovedCylinder", profile, EXTRUSION_LENGTH)
s3d.at(shape, x=0, y=0.8623, z=29.99, rx=0, ry=90, rz=0)
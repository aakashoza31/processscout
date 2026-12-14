import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
GUSSET_EXTEND = 12.0
GUSSET_HEIGHT = 8.0
FILLET_RADIUS = 1.5
PILOT_HOLE_DIAMETER = 3.0
PILOT_HOLE_SPACING = 12.0
PILOT_HOLE_ROWS = 2
PILOT_HOLE_COLS = 3
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_LENGTH = ARM_LENGTH * 0.6

profile_plane = s3d.Frame((-ARM_LENGTH / 2, -ARM_WIDTH / 2, 2), normal=(1, 0, 0), up=(0, 0, 1))
arm = s3d.extrude("Parametric arm", s3d.poly([(0, 0), (ARM_THICKNESS, 0), (ARM_THICKNESS, ARM_WIDTH), (GUSSET_EXTEND, ARM_WIDTH + GUSSET_HEIGHT), (0, ARM_WIDTH + GUSSET_HEIGHT)]), ARM_LENGTH, on=profile_plane)
s3d.fillet(arm, FILLET_RADIUS, edges="side")
rib_center_y = (ARM_WIDTH - RIB_WIDTH) / 2 - ARM_WIDTH / 2
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_LENGTH, on=s3d.Frame((-ARM_LENGTH / 2 + ARM_LENGTH * 0.2, rib_center_y, 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.join(arm, rib)
slope_length = math.sqrt((GUSSET_EXTEND - ARM_THICKNESS) ** 2 + GUSSET_HEIGHT ** 2)
normal_y = GUSSET_HEIGHT / slope_length
normal_z = -(GUSSET_EXTEND - ARM_THICKNESS) / slope_length
face_center_y = (ARM_THICKNESS + GUSSET_EXTEND) / 2 - ARM_WIDTH / 2
face_center_z = ARM_WIDTH + GUSSET_HEIGHT / 2 + 2
hole_depth = math.sqrt(ARM_LENGTH ** 2 + (ARM_WIDTH + GUSSET_HEIGHT) ** 2) * 2
frames = []
for col in range(PILOT_HOLE_COLS):
    for row in range(PILOT_HOLE_ROWS):
        x = (col - (PILOT_HOLE_COLS - 1) / 2) * PILOT_HOLE_SPACING
        offset = (row - (PILOT_HOLE_ROWS - 1) / 2) * PILOT_HOLE_SPACING
        frames.append(s3d.Frame((x, face_center_y + offset * normal_z, face_center_z - offset * normal_y), normal=(0, normal_y, normal_z), up=(1, 0, 0)))
s3d.hole(arm, PILOT_HOLE_DIAMETER, depth=hole_depth, on=frames)

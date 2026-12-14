import sand3d as s3d
import math
ARM_LENGTH = 80
ARM_WIDTH = 30
ARM_THICKNESS = 8
V_GROOVE_DEPTH = 3
V_GROOVE_WIDTH = 6
V_GROOVE_SPACING = 12
RECESS_DEPTH = 2
MOUNT_PLATE_LENGTH = 30
MOUNT_PLATE_WIDTH = 20
MOUNT_HOLE_DIAMETER = 4
MOUNT_HOLE_SPACING = 16
CHAMFER_DISTANCE = 0.5
arm = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
# Grooves are triangular trough profiles cut into the front half of the top.
groove_profile = s3d.poly([(-V_GROOVE_WIDTH/2,0),(0,-V_GROOVE_DEPTH),(V_GROOVE_WIDTH/2,0),(0,0)])
groove = s3d.extrude("groove tool", groove_profile, V_GROOVE_DEPTH)
groove = s3d.at(groove, x=-ARM_LENGTH/2+V_GROOVE_SPACING, y=0, z=ARM_THICKNESS-V_GROOVE_DEPTH)
arm = s3d.cut(arm, s3d.at(s3d.copy(groove), x=-ARM_LENGTH/2+2*V_GROOVE_SPACING, y=0))
arm = s3d.cut(arm, groove)
# remaining equally pitched grooves
for_x = s3d.grid(5, 1, V_GROOVE_SPACING).move(x=-ARM_LENGTH/2+V_GROOVE_SPACING, y=0)
# Build the cutters as one reusable tool and subtract one per frame.
tool = s3d.extrude("groove tool repeated", groove_profile, V_GROOVE_DEPTH)
tool = s3d.at(tool, z=ARM_THICKNESS-V_GROOVE_DEPTH)
arm = s3d.cut(arm, s3d.at(tool, on=for_x))
pocket_x = ARM_LENGTH/2-MOUNT_PLATE_LENGTH/2-5
s3d.pocket(arm, s3d.rect(MOUNT_PLATE_LENGTH, MOUNT_PLATE_WIDTH), depth=RECESS_DEPTH, on=s3d.Frame((pocket_x,0,ARM_THICKNESS)))
s3d.hole(arm, MOUNT_HOLE_DIAMETER, on=s3d.grid(2,1,MOUNT_HOLE_SPACING).move(x=pocket_x,y=0))
s3d.chamfer(arm, CHAMFER_DISTANCE, edges="side", angle=30)
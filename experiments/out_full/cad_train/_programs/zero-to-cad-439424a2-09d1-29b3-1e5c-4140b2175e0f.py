import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
WALL_THICKNESS = 5.0
SLOT_LENGTH = 12.0
CS_HOLE_DIAMETER = 4.0
CS_DIAMETER = 7.0
CS_DEPTH = 2.0
CHAMFER = 0.5

part = s3d.extrude("LBracket", s3d.poly([(-ARM_WIDTH/2, -ARM_LENGTH/2), (ARM_WIDTH/2, -ARM_LENGTH/2), (ARM_WIDTH/2, ARM_LENGTH/2), (ARM_WIDTH/2-WALL_THICKNESS, ARM_LENGTH/2), (ARM_WIDTH/2-WALL_THICKNESS, -ARM_LENGTH/2+WALL_THICKNESS), (-ARM_WIDTH/2, -ARM_LENGTH/2+WALL_THICKNESS)]), ARM_WIDTH)
s3d.chamfer(part, CHAMFER, edges="side")
s3d.pocket(part, s3d.rect(SLOT_LENGTH, WALL_THICKNESS), depth=ARM_WIDTH - 2*WALL_THICKNESS + ARM_WIDTH, on=part.face("top").move(y=-ARM_LENGTH/2 + WALL_THICKNESS/2))
hole_frames = [s3d.Frame((ARM_WIDTH/2, 0, z), normal=(1, 0, 0), up=(0, 0, 1)) for z in (0, ARM_WIDTH/2, ARM_WIDTH)]
s3d.hole(part, CS_HOLE_DIAMETER, on=hole_frames, cbore=(CS_DIAMETER, CS_DEPTH))
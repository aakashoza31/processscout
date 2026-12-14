import sand3d as s3d

ARM_LENGTH = 100.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
CENTRAL_CUTOUT = 40.0
CHAMFER = 2.0
MOUNT_HOLE_DIA = 8.0
MOUNT_HOLE_OFFSET = 20.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
CUTTER_EXTRA = 1.0

blank = s3d.extrude("Cross bracket", s3d.poly([(-ARM_WIDTH/2, -ARM_LENGTH/2), (ARM_WIDTH/2, -ARM_LENGTH/2), (ARM_WIDTH/2, -ARM_WIDTH/2), (ARM_LENGTH/2, -ARM_WIDTH/2), (ARM_LENGTH/2, ARM_WIDTH/2), (ARM_WIDTH/2, ARM_WIDTH/2), (ARM_WIDTH/2, ARM_LENGTH/2), (-ARM_WIDTH/2, ARM_LENGTH/2), (-ARM_WIDTH/2, ARM_WIDTH/2), (-ARM_LENGTH/2, ARM_WIDTH/2), (-ARM_LENGTH/2, -ARM_WIDTH/2), (-ARM_WIDTH/2, -ARM_WIDTH/2)]), ARM_THICKNESS)
opening = s3d.at(s3d.extrude("Opening tool", s3d.rect(CENTRAL_CUTOUT, CENTRAL_CUTOUT), ARM_THICKNESS + CUTTER_EXTRA), z=-CUTTER_EXTRA/2)
s3d.cut(blank, opening)
s3d.chamfer(blank, CHAMFER)
s3d.hole(blank, MOUNT_HOLE_DIA, on=s3d.ring(4, ARM_LENGTH/2-MOUNT_HOLE_OFFSET))
rib_length = ARM_LENGTH - 2*ARM_WIDTH
rib_x = ARM_WIDTH/2 + RIB_WIDTH/2
rib = s3d.extrude("Ribs", s3d.rect(RIB_WIDTH, rib_length), RIB_HEIGHT)
rib_frames = [s3d.Frame((rib_x, 0, ARM_THICKNESS/2-RIB_HEIGHT/2)), s3d.Frame((-rib_x, 0, ARM_THICKNESS/2-RIB_HEIGHT/2)), s3d.Frame((0, rib_x, ARM_THICKNESS/2-RIB_HEIGHT/2)).turn(rz=90), s3d.Frame((0, -rib_x, ARM_THICKNESS/2-RIB_HEIGHT/2)).turn(rz=-90)]
ribs = s3d.at(rib, on=rib_frames)
s3d.join(blank, ribs)
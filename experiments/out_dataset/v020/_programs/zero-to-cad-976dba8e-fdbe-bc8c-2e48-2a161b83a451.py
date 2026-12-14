import sand3d as s3d
LEG_LENGTH = 80.0
LEG_WIDTH = 20.0
MATERIAL_THICKNESS = 8.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 9.0
MOUNT_HOLE_DIAMETER = 4.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0

profile = s3d.poly([(-LEG_WIDTH / 2, -LEG_WIDTH / 2), (LEG_WIDTH / 2, -LEG_WIDTH / 2), (LEG_WIDTH / 2, -LEG_WIDTH / 2 + MATERIAL_THICKNESS), (-LEG_WIDTH / 2 + MATERIAL_THICKNESS, -LEG_WIDTH / 2 + MATERIAL_THICKNESS), (-LEG_WIDTH / 2 + MATERIAL_THICKNESS, LEG_WIDTH / 2), (-LEG_WIDTH / 2, LEG_WIDTH / 2)], fillet=FILLET_RADIUS)
part = s3d.extrude("L_section", profile, LEG_LENGTH)
s3d.chamfer(part, CHAMFER_DISTANCE, angle=1)
s3d.hole(part, HOLE_DIAMETER, on=(-2, -2))
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.Frame((0, -6, LEG_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.Frame((-6, 0, LEG_LENGTH / 2), normal=(0, 1, 0), up=(0, 0, 1)))
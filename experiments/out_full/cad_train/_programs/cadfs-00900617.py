import sand3d as s3d

SIDE_LENGTH = 40.0
EXTRUSION_DEPTH = 40.0
EXTRUSION_OFFSET = 25.0
CHAMFER_WIDTH = 35.5

z_top = EXTRUSION_OFFSET + EXTRUSION_DEPTH
chamfer_y = -SIDE_LENGTH / 2 + CHAMFER_WIDTH
chamfer_z = z_top - CHAMFER_WIDTH
profile = s3d.poly([(-SIDE_LENGTH / 2, 0), (SIDE_LENGTH / 2, 0), (SIDE_LENGTH / 2, EXTRUSION_DEPTH), (chamfer_y, EXTRUSION_DEPTH), (-SIDE_LENGTH / 2, chamfer_z - EXTRUSION_OFFSET)])
part = s3d.extrude("ChamferedExtrusion", profile, SIDE_LENGTH)
s3d.transform(part, rx=90, rz=90, x=0, y=0, z=0)
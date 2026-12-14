import sand3d as s3d
import math

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
CENTRAL_HOLE_DIA = 20.0
CHAMFER_SIZE = 1.0
RIB_BAR_WIDTH = 4.0
RIB_ANGLE_DEG = 45.0
RIB_OFFSET_Z = 0.0

rib_length = (PLATE_WIDTH**2 + PLATE_HEIGHT**2) ** 0.5
base = s3d.box("Base", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(base, CENTRAL_HOLE_DIA)
rib = s3d.box("Rib", RIB_BAR_WIDTH, rib_length, PLATE_THICKNESS)
rib = s3d.at(rib, z=RIB_OFFSET_Z, rz=RIB_ANGLE_DEG)
rib_other = s3d.box("Rib", RIB_BAR_WIDTH, rib_length, PLATE_THICKNESS)
rib_other = s3d.at(rib_other, z=RIB_OFFSET_Z, rz=-RIB_ANGLE_DEG)
s3d.join(base, rib, rib_other)
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")
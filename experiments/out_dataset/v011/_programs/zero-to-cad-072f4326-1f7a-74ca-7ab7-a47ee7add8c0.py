import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
V_GROOVE_DEPTH = 2.0
V_GROOVE_ANGLE = 60.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET = 10.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_EXTRUDE = 3.0
RIB_SPACING = 12.0

base = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
half_v_width = V_GROOVE_DEPTH / math.tan(math.radians(V_GROOVE_ANGLE / 2.0))
groove = s3d.extrude("V_Groove_Cutter", s3d.poly([(-half_v_width, 0), (0, -V_GROOVE_DEPTH), (half_v_width, 0)]), PLATE_THICKNESS + 2 * PLATE_THICKNESS)
s3d.cut(base, s3d.at(groove, z=-PLATE_THICKNESS))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, 2 * MOUNT_HOLE_OFFSET))
num_ribs = int((PLATE_LENGTH - RIB_SPACING) // RIB_SPACING)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_EXTRUDE), on=s3d.grid(num_ribs, 1, RIB_SPACING).move(x=-RIB_SPACING / 2), z=PLATE_THICKNESS)
s3d.join(base, ribs)

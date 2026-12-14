import sand3d as s3d

TRI_BASE = 80.0
TRI_HEIGHT = 70.0
EXTRUDE_LEN = 30.0
RECESS_DIA = 12.0
FILLET_RAD = 4.0
CHAMFER_LEN = 2.0
MOUNT_HOLE_DIA = 8.0
MOUNT_HOLE_SPACING = 40.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 6.0
RIB_SPACING = 30.0
RIB_OVERLAP = 0.5

base = s3d.extrude("base", s3d.poly([(-TRI_BASE / 2, 0), (TRI_BASE / 2, 0), (0, TRI_HEIGHT)]), EXTRUDE_LEN)
s3d.hole(base, RECESS_DIA, on=(0, 0))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT + RIB_OVERLAP), on=s3d.grid(2, 1, RIB_SPACING).move(y=RIB_HEIGHT / 2, z=EXTRUDE_LEN - RIB_OVERLAP))
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_LEN, edges="bottom")
import sand3d as s3d

MOLD_LENGTH = 80.0
MOLD_WIDTH = 40.0
MOLD_THICKNESS = 10.0
RIB_HEIGHT = 15.0
RIB_BASE = 8.0
RIB_SETBACK = 5.0
FILLET_RADIUS = 0.2
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_MARGIN = 5.0

base = s3d.box("Base", MOLD_LENGTH, MOLD_WIDTH, MOLD_THICKNESS)
hole_x = MOLD_LENGTH / 2 - MOUNT_HOLE_MARGIN - MOUNT_HOLE_DIA / 2
hole_y = MOLD_WIDTH / 2 - MOUNT_HOLE_MARGIN - MOUNT_HOLE_DIA / 2
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * hole_x, 2 * hole_y))
notch_half_width = RIB_BASE * 0.2 / 2
notch_height = RIB_HEIGHT * 0.2
rib_profile = s3d.poly([(-RIB_BASE / 2, 0), (-notch_half_width, 0), (-notch_half_width, notch_height), (notch_half_width, notch_height), (notch_half_width, 0), (RIB_BASE / 2, 0), (0, RIB_HEIGHT)])
rib_length = MOLD_LENGTH - 2 * RIB_SETBACK
for y_position in [-MOLD_WIDTH / 4, 0, MOLD_WIDTH / 4]:
    rib = s3d.extrude("Rib", rib_profile, rib_length, on=s3d.Frame((-MOLD_LENGTH / 2 + RIB_SETBACK, y_position, MOLD_THICKNESS), normal=(1, 0, 0), up=(0, 0, 1)))
    s3d.fillet(rib, FILLET_RADIUS)
    s3d.join(base, rib)

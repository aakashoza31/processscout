import sand3d as s3d

LUG_LENGTH = 60.0
LUG_WIDTH = 30.0
LUG_THICKNESS = 8.0
CORNER_FILLET_RADIUS = 5.0
THROUGH_HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 4.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 20.0
RIB_WIDTH = 8.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 5.0
RIB_POCKET_DEPTH = 2.0
CHAMFER_DISTANCE = 1.0

base = s3d.extrude("Base", s3d.rect(LUG_LENGTH, LUG_WIDTH, r=CORNER_FILLET_RADIUS), LUG_THICKNESS)
s3d.hole(base, THROUGH_HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING))
rib_center_offset = -LUG_LENGTH / 2 + RIB_WIDTH / 2 + 5
rib_centers = [(-rib_center_offset, 0), (rib_center_offset, 0)]
for x, y in rib_centers:
    rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT)
    rib = s3d.at(rib, x=x, z=LUG_THICKNESS)
    base = s3d.join(base, rib)
    pocket = s3d.box("Rib pocket", RIB_WIDTH - 2, RIB_THICKNESS - 2, RIB_POCKET_DEPTH)
    pocket = s3d.at(pocket, x=x, y=0, z=LUG_THICKNESS + RIB_HEIGHT - RIB_POCKET_DEPTH)
    base = s3d.cut(base, pocket)
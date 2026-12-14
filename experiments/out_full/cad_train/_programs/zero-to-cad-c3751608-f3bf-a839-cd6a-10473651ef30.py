import sand3d as s3d

OUTER_DIA = 80.0
INNER_DIA = 40.0
THICKNESS = 15.0
CENTRAL_HOLE_DIA = 20.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 30.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
RIB_COUNT = 6
CHAMFER_DIST = 1.0

base = s3d.extrude("base", s3d.circle(OUTER_DIA), THICKNESS)
s3d.hole(base, INNER_DIA)
s3d.chamfer(base, CHAMFER_DIST, angle=30.0)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
slot_center_y = (INNER_DIA / 2 + OUTER_DIA / 2) / 2
slot = s3d.at(s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS), y=slot_center_y)
s3d.cut(base, slot)
rib_radius = INNER_DIA / 2 + RIB_THICKNESS / 2
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_radius))
s3d.join(base, ribs)

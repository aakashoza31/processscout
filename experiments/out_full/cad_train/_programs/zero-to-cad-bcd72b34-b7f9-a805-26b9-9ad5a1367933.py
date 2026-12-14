import sand3d as s3d

INNER_DIA = 30.0
OUTER_DIA = 50.0
BASE_THICKNESS = 10.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 10.0
CENTRAL_HOLE_DIA = 12.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 60.0
KEY_SLOT_WIDTH = 6.0
KEY_SLOT_DEPTH = 4.0
INTERNAL_RIB_THICKNESS = 2.0
EDGE_FILLET = 0.5

r_inner = INNER_DIA / 2
r_outer = OUTER_DIA / 2
r_rib_outer = r_outer + RIB_WIDTH
body_height = BASE_THICKNESS + RIB_HEIGHT
body = s3d.cylinder("Revolved body", 2 * r_rib_outer, body_height)
s3d.hole(body, 2 * r_inner, depth=BASE_THICKNESS)
s3d.hole(body, 2 * r_outer, on=body.face("top"), depth=RIB_HEIGHT)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_SPACING / 2), depth=body_height)
slot = s3d.box("Key slot cutter", KEY_SLOT_WIDTH, RIB_HEIGHT, KEY_SLOT_DEPTH)
slot = s3d.at(slot, x=r_outer + RIB_WIDTH / 2, y=-(BASE_THICKNESS + RIB_HEIGHT / 2), z=KEY_SLOT_DEPTH / 2)
s3d.cut(body, slot)
rib_start = INNER_DIA / 2 + 3
rib_end = OUTER_DIA / 2 - 3
rib = s3d.tube("Internal rib", 2 * rib_end, 2 * rib_start, INTERNAL_RIB_THICKNESS)
rib = s3d.at(rib, z=BASE_THICKNESS / 2)
s3d.join(body, rib)
s3d.transform(body, rx=90)
s3d.transform(body, y=body_height / 2)

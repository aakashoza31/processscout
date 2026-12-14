import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 15.0
WALL_THICKNESS = 3.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 12.0
COUNTERSINK_DIA = 5.0
SET_SCREW_DIA = 3.0
COUNTERSINK_ANGLE = 90.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIA = 4.0
MOUNT_SPACING = 30.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0

slot_cut_height = BLOCK_HEIGHT - 2 * WALL_THICKNESS
outer = s3d.poly([(-39.2,-20),(39.2,-20),(40,-19.2),(40,19.2),(39.2,20),(-39.2,20),(-40,19.2),(-40,-19.2)])
inner = s3d.poly([(-36.2,-17),(36.2,-17),(37,-16.2),(37,16.2),(36.2,17),(-36.2,17),(-37,16.2),(-37,-16.2)])
body = s3d.extrude("frame", outer, BLOCK_HEIGHT)
s3d.pocket(body, inner, depth=BLOCK_HEIGHT)
s3d.cut(body, s3d.at(s3d.box("slot", SLOT_DEPTH, SLOT_DEPTH+WALL_THICKNESS, slot_cut_height), y=BLOCK_WIDTH/2-SLOT_DEPTH/2+WALL_THICKNESS/2, z=WALL_THICKNESS))
rib = s3d.box("rib", RIB_WIDTH, WALL_THICKNESS*2, RIB_HEIGHT)
ribs = [s3d.at(s3d.copy(rib), x=x, y=y, z=BLOCK_HEIGHT) for x in (-37,-25,-13,-1,11,23,35) for y in (18.5,-18.5)]
s3d.delete(rib)
body = s3d.join(body, ribs)
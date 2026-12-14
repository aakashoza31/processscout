import sand3d as s3d

OUTER_RADIUS = 30.0
WALL_THICKNESS = 3.0
RIB_HEIGHT = 5.0
BASE_HEIGHT = 12.0
TOTAL_HEIGHT = BASE_HEIGHT + RIB_HEIGHT
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
SLOT_LENGTH = 14.0
SLOT_WIDTH = 4.0
KEY_RADIUS = 4.0
KEYHOLE_OFFSET_Y = 0.0
CHAMFER_DIST = 0.8

part = s3d.cylinder("Part", 2 * (OUTER_RADIUS + RIB_HEIGHT), RIB_HEIGHT)
wall_outer = s3d.at(s3d.cylinder("wall_outer", 2 * OUTER_RADIUS, BASE_HEIGHT - RIB_HEIGHT), z=RIB_HEIGHT)
wall_inner = s3d.at(s3d.cylinder("wall_inner", 2 * INNER_RADIUS, BASE_HEIGHT - RIB_HEIGHT + 2.0), z=RIB_HEIGHT - 1.0)
s3d.cut(wall_outer, wall_inner)
s3d.join(part, wall_outer)

cutter_depth = WALL_THICKNESS + 2.0
cutter_center_x = OUTER_RADIUS - WALL_THICKNESS / 2
slot_center_z = BASE_HEIGHT / 2
slot = s3d.at(s3d.box("slot", cutter_depth, SLOT_LENGTH, SLOT_WIDTH), x=cutter_center_x, y=KEYHOLE_OFFSET_Y, z=slot_center_z - SLOT_WIDTH / 2)
s3d.cut(part, slot)
key = s3d.at(s3d.cylinder("key", 2 * KEY_RADIUS, cutter_depth), x=cutter_center_x, y=KEYHOLE_OFFSET_Y + SLOT_LENGTH / 2, z=slot_center_z, ry=90)
s3d.cut(part, key)
s3d.chamfer(part, CHAMFER_DIST, edges="top")
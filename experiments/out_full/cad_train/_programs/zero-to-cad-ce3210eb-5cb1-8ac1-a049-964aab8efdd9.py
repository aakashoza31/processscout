import sand3d as s3d

BASE_HEX_DIA = 80.0
BASE_HEIGHT = 20.0
TOTAL_HEIGHT = 80.0
TOP_RADIUS = 30.0
WALL_THICKNESS = 3.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 25.0
THREAD_HOLE_DIA = 8.0
RIB_COUNT = 6
RIB_WIDTH = 5.0
RIB_THICKNESS = 2.0

inner_hex_dia = BASE_HEX_DIA - 2 * WALL_THICKNESS
inner_top_radius = TOP_RADIUS - WALL_THICKNESS
rib_x = BASE_HEX_DIA / 2 - WALL_THICKNESS - RIB_THICKNESS / 2
outer = s3d.loft("outer shell", s3d.at(s3d.polygon(6, BASE_HEX_DIA)), s3d.at(s3d.circle(2 * TOP_RADIUS), z=TOTAL_HEIGHT))
inner = s3d.loft("inner void", s3d.at(s3d.polygon(6, inner_hex_dia)), s3d.at(s3d.circle(2 * inner_top_radius), z=TOTAL_HEIGHT))
part = s3d.cut(outer, inner)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS), TOTAL_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_x))
s3d.join(part, ribs)
s3d.hole(part, MOUNT_HOLE_DIA, on=(MOUNT_HOLE_OFFSET, 0))
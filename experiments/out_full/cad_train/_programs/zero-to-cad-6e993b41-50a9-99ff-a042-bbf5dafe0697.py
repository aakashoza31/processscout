import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 60.0
HEX_HEIGHT = 30.0
WALL_THICKNESS = 4.0
RIM_HEIGHT = 5.0
CHAMFER_SIZE = 2.0
THREAD_DIA = 12.0
THREAD_LENGTH = 20.0
MOUNT_HOLE_DIA = 5.0
MOUNT_OFFSET = 20.0
RIB_THICKNESS = WALL_THICKNESS
RIB_HEIGHT = 8.0
RIB_DEPTH = 6.0
HEX_RADIUS = HEX_FLAT_TO_FLAT / (2 * math.cos(math.pi / 6))
APOTHEM = HEX_FLAT_TO_FLAT / 2

body = s3d.extrude("body", s3d.polygon(6, HEX_RADIUS * 2), HEX_HEIGHT - CHAMFER_SIZE)
top = s3d.extrude("beveled_top", s3d.polygon(6, (HEX_RADIUS - CHAMFER_SIZE / math.cos(math.pi / 6)) * 2), CHAMFER_SIZE, taper=45)
top = s3d.at(top, z=HEX_HEIGHT - CHAMFER_SIZE)
body = s3d.join(body, top)
inner = s3d.extrude("inner_cavity", s3d.polygon(6, (HEX_RADIUS - WALL_THICKNESS) * 2), HEX_HEIGHT - RIM_HEIGHT)
s3d.cut(body, inner)
s3d.hole(body, THREAD_DIA, depth=THREAD_LENGTH)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, 2 * MOUNT_OFFSET).move(y=0))
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(1, 2, 0, 2 * MOUNT_OFFSET))
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_DEPTH)
rib = s3d.at(rib, x=APOTHEM, y=0, z=HEX_HEIGHT / 2)
s3d.join(body, rib)
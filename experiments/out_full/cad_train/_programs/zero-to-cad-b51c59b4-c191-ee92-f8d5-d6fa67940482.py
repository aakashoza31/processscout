import sand3d as s3d
import math

NUM_TEETH = 28
HUB_THICKNESS = 15.0
ROOT_RADIUS = 24.0
TOOTH_HEIGHT = 5.0
OUTER_RADIUS = ROOT_RADIUS + TOOTH_HEIGHT
HOLE_DIAMETER = 10.0
COUNTERBORE_DIAMETER = 15.0
COUNTERBORE_DEPTH = 5.0
CHAMFER_DIST = 0.8
MOUNT_TAB_WIDTH = 8.0
MOUNT_TAB_HEIGHT = 12.0
MOUNT_TAB_THICKNESS = 4.0
MOUNT_HOLE_DIA = 4.0
RIB_WIDTH = 4.0
RIB_LENGTH = ROOT_RADIUS * 0.6

hub = s3d.cylinder("hub", 2 * ROOT_RADIUS, HUB_THICKNESS)
half_angle = math.pi / NUM_TEETH
tooth = s3d.extrude("tooth", s3d.poly([(ROOT_RADIUS * math.cos(half_angle) - 0.1, -ROOT_RADIUS * math.sin(half_angle)), (OUTER_RADIUS * math.cos(half_angle), -OUTER_RADIUS * math.sin(half_angle)), (OUTER_RADIUS * math.cos(half_angle), OUTER_RADIUS * math.sin(half_angle)), (ROOT_RADIUS * math.cos(half_angle) - 0.1, ROOT_RADIUS * math.sin(half_angle))]), HUB_THICKNESS)
s3d.join(hub, s3d.at(tooth, on=s3d.ring(NUM_TEETH, 0)))
s3d.hole(hub, HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
tab = s3d.extrude("mount_tab", s3d.rect(MOUNT_TAB_WIDTH, MOUNT_TAB_THICKNESS), MOUNT_TAB_HEIGHT)
tabs = s3d.at(tab, on=s3d.ring(4, ROOT_RADIUS + MOUNT_TAB_THICKNESS / 2).turn(rz=90).move(z=HUB_THICKNESS / 2))
s3d.join(hub, tabs)
holes = s3d.ring(4, ROOT_RADIUS + MOUNT_TAB_THICKNESS / 2).turn(rx=90).move(z=HUB_THICKNESS / 2 + MOUNT_TAB_HEIGHT / 2)
s3d.hole(hub, MOUNT_HOLE_DIA, depth=MOUNT_TAB_WIDTH + MOUNT_TAB_THICKNESS, on=holes)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), HUB_THICKNESS)
rib_y = s3d.at(rib, y=RIB_LENGTH / 2)
rib_x = s3d.at(s3d.copy(rib_y), rz=90)
s3d.join(hub, rib_y, rib_x)
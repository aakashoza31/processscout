import sand3d as s3d

HUB_RADIUS = 20.0
HUB_HEIGHT = 10.0
FIN_HEIGHT = 30.0
FIN_THICKNESS_ROOT = 2.0
FIN_THICKNESS_TIP = 5.0
NUM_FINS = 12
BASE_THICKNESS = 5.0
BASE_EXTEND = 10.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_RADIUS = HUB_RADIUS * 0.6

hub_total_height = HUB_HEIGHT + FIN_HEIGHT
fin_root_radius = HUB_RADIUS + FIN_THICKNESS_ROOT
fin_tip_radius = HUB_RADIUS + FIN_THICKNESS_TIP
base_radius = HUB_RADIUS + BASE_EXTEND
hole_cut_depth = BASE_THICKNESS + HUB_HEIGHT + FIN_HEIGHT
hole_cut_center_z = (FIN_HEIGHT - BASE_THICKNESS) / 2

body = s3d.cylinder("hub", HUB_RADIUS * 2, hub_total_height)
base = s3d.at(s3d.cylinder("base", base_radius * 2, BASE_THICKNESS), z=-BASE_THICKNESS)
s3d.join(body, base)
fin = s3d.at(s3d.cone("fin body", fin_root_radius * 2, FIN_HEIGHT, d2=fin_tip_radius * 2), z=HUB_HEIGHT)
s3d.join(body, fin)
s3d.hole(body, MOUNT_HOLE_DIA, depth=hole_cut_depth, on=s3d.ring(4, MOUNT_HOLE_RADIUS).move(z=hole_cut_center_z))
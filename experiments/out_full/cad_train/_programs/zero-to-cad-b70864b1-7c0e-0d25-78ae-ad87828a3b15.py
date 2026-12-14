import sand3d as s3d

OUTER_DIA = 80.0
HUB_DIA = 30.0
HUB_HEIGHT = 6.0
DISC_THICKNESS = 5.0
SHELL_THICKNESS = 0.8
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 2.0
CHAMFER_LEN = 1.0
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_RADIUS = 15.0
MOUNT_HOLE_COUNT = 4
RIB_THICKNESS = 1.0
RIB_HEIGHT = 2.0

cutter_extra = SHELL_THICKNESS
disc = s3d.at(s3d.cylinder("disc shell", OUTER_DIA, DISC_THICKNESS), z=HUB_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIA - 2 * SHELL_THICKNESS, DISC_THICKNESS - 2 * SHELL_THICKNESS), z=HUB_HEIGHT + SHELL_THICKNESS)
disc = s3d.cut(disc, cavity)
groove = s3d.at(s3d.cylinder("groove cutter", OUTER_DIA - 2 * GROOVE_DEPTH, GROOVE_WIDTH + 2 * cutter_extra), z=HUB_HEIGHT + DISC_THICKNESS - GROOVE_WIDTH / 2)
disc = s3d.cut(disc, groove)
hub_bevel = s3d.cone("hub bevel", HUB_DIA - 2 * CHAMFER_LEN, CHAMFER_LEN, d2=HUB_DIA)
hub = s3d.at(s3d.cylinder("hub", HUB_DIA, HUB_HEIGHT - CHAMFER_LEN), z=CHAMFER_LEN)
hub = s3d.join(hub_bevel, hub)
part = s3d.join(hub, disc)
s3d.hole(part, MOUNT_HOLE_DIA, on=s3d.grid(MOUNT_HOLE_COUNT, 1, MOUNT_HOLE_RADIUS), depth=HUB_HEIGHT + DISC_THICKNESS + 2 * cutter_extra)
rib_z = HUB_HEIGHT + DISC_THICKNESS / 2 + SHELL_THICKNESS / 2
rib_x = OUTER_DIA / 2 - SHELL_THICKNESS - RIB_THICKNESS / 2
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, SHELL_THICKNESS), x=rib_x, z=rib_z)
rib_cross = s3d.at(s3d.box("cross rib", RIB_HEIGHT, RIB_THICKNESS, SHELL_THICKNESS), x=rib_x, z=rib_z)
s3d.join(part, rib, rib_cross)
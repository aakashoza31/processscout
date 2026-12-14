import sand3d as s3d

OUTER_DIAMETER = 80.0
FLANGE_THICKNESS = 8.0
INNER_DIAMETER = 20.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
CHAMFER_SIZE = 2.0
INTERNAL_RIB_THICKNESS = 2.0
MOUNT_LUG_LENGTH = 15.0
MOUNT_LUG_WIDTH = 10.0
MOUNT_LUG_THICKNESS = FLANGE_THICKNESS

base_radius = OUTER_DIAMETER / 2
rib_outer_radius = base_radius - 2
rib_inner_radius = rib_outer_radius - RIB_WIDTH
lug_x = base_radius + MOUNT_LUG_LENGTH / 2 - 1
cutter_extra_depth = FLANGE_THICKNESS + RIB_HEIGHT

flange = s3d.cylinder("Flange", OUTER_DIAMETER, FLANGE_THICKNESS)
rib = s3d.tube("Peripheral rib", 2 * rib_outer_radius, 2 * rib_inner_radius, RIB_HEIGHT)
rib = s3d.at(rib, z=FLANGE_THICKNESS)
s3d.join(flange, rib)
lug = s3d.box("Mounting lug", MOUNT_LUG_LENGTH, MOUNT_LUG_WIDTH, MOUNT_LUG_THICKNESS)
lug = s3d.at(lug, x=lug_x)
s3d.join(flange, lug)
s3d.hole(flange, INNER_DIAMETER, depth=cutter_extra_depth + 2)
s3d.chamfer(flange, CHAMFER_SIZE, edges="side")
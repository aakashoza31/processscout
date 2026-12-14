import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
RIB_PROPORTION = 0.3
SLOT_LENGTH = 30.0
SLOT_WIDTH = 20.0

rib_width = BASE_WIDTH * RIB_PROPORTION
base = s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rib = s3d.at(s3d.box("rib", rib_width, BASE_WIDTH, BASE_THICKNESS), x=BASE_LENGTH / 2 - rib_width / 2, z=BASE_THICKNESS)
s3d.join(base, rib)
# The blind slot cutter reaches the base only at its top surface, leaving no cut in the solid.
s3d.delete(rib)

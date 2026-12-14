import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
RIB_THICKNESS = 8.0
RIB_OVERLAP = 2.0
EMBED_DEPTH = 1.0
RIB_HEIGHT = 12.0

base = s3d.box("Base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib_offset = PLATE_WIDTH / 2 - RIB_OVERLAP
rib_total_height = RIB_HEIGHT + EMBED_DEPTH
rib = s3d.box("Left Rib", RIB_THICKNESS, PLATE_LENGTH, rib_total_height)
rib = s3d.at(rib, x=-rib_offset, z=EMBED_DEPTH)
s3d.join(base, rib)
import sand3d as s3d

OUTER_DIAMETER = 80.0
CAP_THICKNESS = 10.0
PAD_DIAMETER = 30.0
PAD_HEIGHT = 5.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 3.0
RIB_COUNT = 12
BEVEL_HEIGHT = 0.5

result = s3d.cylinder("result", OUTER_DIAMETER, CAP_THICKNESS)
pad = s3d.at(s3d.cylinder("pad", PAD_DIAMETER, PAD_HEIGHT), z=CAP_THICKNESS)
s3d.join(result, pad)
rib_length = OUTER_DIAMETER / 2 - PAD_DIAMETER / 2
rib_center_radius = PAD_DIAMETER / 2 + rib_length / 2
rib = s3d.box("rib", RIB_WIDTH, rib_length, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0), x=rib_center_radius, z=CAP_THICKNESS)
s3d.join(result, ribs)
cutter_height = OUTER_DIAMETER / 2 - BEVEL_HEIGHT
cutter = s3d.at(s3d.cone("cutter", 2 * BEVEL_HEIGHT, cutter_height, d2=OUTER_DIAMETER), z=CAP_THICKNESS - BEVEL_HEIGHT)
s3d.cut(result, cutter)
import sand3d as s3d
import math

RACK_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 10.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 15.0
RIB_OVERLAP = 0.5
TOOTH_WIDTH = 6.0
TOOTH_HEIGHT = 8.0
TOOTH_DEPTH = 5.0
TOOTH_PITCH = 12.0
FILLET_RADIUS = 1.0

num_teeth = int(math.floor(RACK_LENGTH / TOOTH_PITCH))
rib_center_y = BASE_WIDTH / 2 + RIB_THICKNESS / 2 - RIB_OVERLAP
rib_outer_y = rib_center_y + RIB_THICKNESS / 2

rack = s3d.box("rack", RACK_LENGTH, BASE_WIDTH, BASE_THICKNESS)
rib = s3d.at(s3d.box("rib", RACK_LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=rib_center_y)
rib_pair = [rib, s3d.transform(s3d.copy(rib), mirror="y")]
s3d.join(rack, rib_pair)
cutters = s3d.at(s3d.box("tooth_cutter", TOOTH_WIDTH, TOOTH_DEPTH, TOOTH_HEIGHT), on=s3d.grid(num_teeth, 1, TOOTH_PITCH), y=rib_outer_y - TOOTH_DEPTH / 2, z=(RIB_HEIGHT - TOOTH_HEIGHT) / 2)
s3d.cut(rack, cutters)
s3d.fillet(rack, FILLET_RADIUS, edges="top")
import sand3d as s3d
import math

OUTER_DIA = 100.0
INNER_DIA = 20.0
THICKNESS = 15.0
RIB_COUNT = 8
RIB_WIDTH = 5.0
CHAMFER_SIZE = 2.0
TOOTH_COUNT = 20
TOOTH_DEPTH = 4.0

outer_radius = OUTER_DIA / 2
inner_radius = INNER_DIA / 2
rib_length = outer_radius - inner_radius - 2.0
rib_center_radius = inner_radius + rib_length / 2
tooth_center_radius = outer_radius - TOOTH_DEPTH / 2
cutter_depth = THICKNESS + 2.0
cutter_z = THICKNESS / 2

disk = s3d.cylinder("Part", OUTER_DIA, THICKNESS)
s3d.hole(disk, INNER_DIA)
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, rib_length), THICKNESS), on=s3d.ring(RIB_COUNT, rib_center_radius))
s3d.join(disk, ribs)
tooth_width = (math.pi * OUTER_DIA / TOOTH_COUNT) * 0.8
tooth_cutter = s3d.at(s3d.box("tooth gap", tooth_width, TOOTH_DEPTH, cutter_depth), z=cutter_z, on=s3d.ring(TOOTH_COUNT, tooth_center_radius))
s3d.cut(disk, tooth_cutter)
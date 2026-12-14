import sand3d as s3d

OVERALL_DIAMETER = 80.0
BASE_THICKNESS = 20.0
WALL_THICKNESS = 5.0
SPLIT_GAP_WIDTH = 2.0
SPLIT_ANGLE_DEG = 30.0
RIB_COUNT = 6
RIB_WIDTH = 6.0
RIB_DEPTH = 4.0
RIB_HEIGHT = 8.0
CHAMFER_SIZE = 0.8
GAP_FRACTION = 0.9

outer_radius = OVERALL_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
cut_thickness = BASE_THICKNESS * GAP_FRACTION
gap_z = (BASE_THICKNESS - cut_thickness) / 2
rib_z = (BASE_THICKNESS - RIB_HEIGHT) / 2
rib_center_x = outer_radius + RIB_DEPTH / 2

base = s3d.cylinder("base", OVERALL_DIAMETER, BASE_THICKNESS)
cavity = s3d.at(s3d.cylinder("cavity", 2 * inner_radius, BASE_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(base, cavity)
gap = s3d.at(s3d.box("split gap", SPLIT_GAP_WIDTH, OVERALL_DIAMETER * 1.2, cut_thickness), z=gap_z, rz=SPLIT_ANGLE_DEG)
s3d.cut(base, gap)

def rib(on):
    return s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=rib_center_x, z=rib_z, on=on)

ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=rib_center_x, z=rib_z, on=s3d.ring(RIB_COUNT, 0))
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)

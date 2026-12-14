import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 5.0
RIM_FILLET_RADIUS = 0.5
RIB_WIDTH = 4.0
RIB_DEPTH = 2.0
RIB_OVERLAP = THICKNESS / 1000

base = s3d.cylinder("Base", OUTER_DIAMETER, THICKNESS)
s3d.chamfer(base, RIM_FILLET_RADIUS, edges="top bottom", angle=30)
rib_height = RIB_DEPTH + RIB_OVERLAP
rib = s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, rib_height)
rib = s3d.at(rib, z=(-RIB_DEPTH + RIB_OVERLAP) / 2)
s3d.join(base, rib)
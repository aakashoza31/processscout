import sand3d as s3d

ARM_LENGTH = 80.0
ARM_DEPTH = 12.0
WEB_HEIGHT = 60.0
THICKNESS = 6.0
FLANGE_WIDTH = 40.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 4.0
RIB_OFFSET_Y = 10.0
HOLE_DIA = 8.0
FILLET_RADIUS = 1.0
CHAMFER_DIST = 0.6

base = s3d.extrude("base", s3d.rect(THICKNESS, WEB_HEIGHT), ARM_DEPTH)
flange = s3d.extrude("flange", s3d.rect(FLANGE_WIDTH, THICKNESS), ARM_DEPTH)
s3d.join(base, flange)
s3d.fillet(base, FILLET_RADIUS, edges="side")
rib = s3d.box("rib", ARM_DEPTH, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.chamfer(rib, CHAMFER_DIST, edges="side")
rib_center_x = FLANGE_WIDTH / 2 + ARM_DEPTH / 2
rib_base_z = ARM_DEPTH / 2 + RIB_OFFSET_Y - RIB_HEIGHT / 2
rib_a = s3d.at(s3d.copy(rib), x=-rib_center_x, y=0, z=rib_base_z)
rib_b = s3d.at(rib, x=rib_center_x, y=0, z=rib_base_z)
s3d.join(base, rib_a, rib_b)
s3d.hole(base, HOLE_DIA, depth=ARM_DEPTH)
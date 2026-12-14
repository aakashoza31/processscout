import sand3d as s3d
BASE_WIDTH = 60.0
BASE_DEPTH = 40.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 12.0
RIB_WIDTH = 20.0
RIB_THICKNESS = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 5.0
base_profile = s3d.poly([(-BASE_WIDTH / 2, -BASE_DEPTH / 2), (BASE_WIDTH / 2, -BASE_DEPTH / 2), (BASE_WIDTH / 2, BASE_DEPTH / 2 - NOTCH_DEPTH), (BASE_WIDTH / 2 - NOTCH_WIDTH, BASE_DEPTH / 2), (-BASE_WIDTH / 2, BASE_DEPTH / 2)])
base = s3d.extrude("Base", base_profile, BASE_THICKNESS)
rib = s3d.box("Central Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
s3d.fillet(base, FILLET_RADIUS, edges="all")
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
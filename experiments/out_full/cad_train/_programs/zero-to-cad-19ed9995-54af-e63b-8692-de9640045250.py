import sand3d as s3d
RIB_LENGTH = 45.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 6.0
CENTRAL_THICKNESS = 8.0
HOLE_DIAMETER = 8.0
FILLET_RADIUS = 2.0
RIB_SPAN = 2 * RIB_LENGTH + CENTRAL_THICKNESS
CUTTER_CLEARANCE = 2 * FILLET_RADIUS
CUTTER_LENGTH = RIB_SPAN + 2 * CUTTER_CLEARANCE
BASE_Z = RIB_SPAN / 2

hub = s3d.box("hub", CENTRAL_THICKNESS, CENTRAL_THICKNESS, CENTRAL_THICKNESS)
s3d.fillet(hub, FILLET_RADIUS)
s3d.at(hub, z=BASE_Z)
x_rib = s3d.at(s3d.box("x rib", RIB_SPAN, RIB_WIDTH, RIB_THICKNESS), z=BASE_Z - RIB_THICKNESS / 2)
y_rib = s3d.at(s3d.box("y rib", RIB_WIDTH, RIB_SPAN, RIB_THICKNESS), z=BASE_Z - RIB_THICKNESS / 2)
z_rib = s3d.at(s3d.box("z rib", RIB_WIDTH, RIB_THICKNESS, RIB_SPAN), z=0)
s3d.join(hub, x_rib, y_rib, z_rib)
s3d.hole(hub, HOLE_DIAMETER, depth=CUTTER_LENGTH, on=s3d.Frame((0, 0, BASE_Z), normal=(1, 0, 0)))
s3d.hole(hub, HOLE_DIAMETER, depth=CUTTER_LENGTH, on=s3d.Frame((0, 0, BASE_Z), normal=(0, 1, 0)))
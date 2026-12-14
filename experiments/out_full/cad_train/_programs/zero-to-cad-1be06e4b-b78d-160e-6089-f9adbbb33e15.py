import sand3d as s3d
PLATE_LENGTH = 90.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
TRI_BASE = 30.0
TRI_DEPTH = 5.0
RIB_WIDTH = 6.0
HOLE_DIAMETER = 5.5
HOLE_SPACING = 30.0
HOLE_COUNT = 3
CHAMFER_DIST = 1.0
STIFFENER_WIDTH = 8.0
STIFFENER_HEIGHT = 4.0
STIFFENER_OFFSET = 15.0

plate = s3d.extrude("plate_and_side_rib", s3d.poly([(-44, -30), (44, -30), (45, -29), (45, 35), (44, 36), (-44, 36), (-45, 35), (-45, -29)]), PLATE_THICKNESS, both=True)
pocket = s3d.extrude("triangular_pocket", s3d.polygon(3, TRI_BASE), PLATE_THICKNESS / 2 + TRI_DEPTH)
pocket = s3d.at(pocket, z=-PLATE_THICKNESS / 2 - TRI_DEPTH, rz=90)
s3d.cut(plate, pocket)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
rib = s3d.box("stiffener", STIFFENER_WIDTH, PLATE_WIDTH - 2 * RIB_WIDTH, STIFFENER_HEIGHT)
rib = s3d.at(rib, z=-PLATE_THICKNESS / 2 - STIFFENER_HEIGHT / 2)
ribs = s3d.at(rib, on=s3d.grid(2, 1, STIFFENER_OFFSET * 2))
s3d.join(plate, ribs)
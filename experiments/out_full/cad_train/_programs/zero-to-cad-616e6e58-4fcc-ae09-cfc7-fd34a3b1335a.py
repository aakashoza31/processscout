import sand3d as s3d

PLATE_LENGTH = 70.0
PLATE_WIDTH = 30.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 3.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 6.0
BLIND_HOLE_DIAMETER = 5.0
BLIND_HOLE_DEPTH = 4.0
CHAMFER_SIZE = 0.5
FILLET_RADIUS = 1.0

plate = s3d.extrude("plate", s3d.poly([(-PLATE_LENGTH / 2, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2, -PLATE_WIDTH / 2), (PLATE_LENGTH / 2, PLATE_WIDTH / 2 - CORNER_RADIUS), (PLATE_LENGTH / 2 - CORNER_RADIUS, PLATE_WIDTH / 2), (-PLATE_LENGTH / 2, PLATE_WIDTH / 2)]), PLATE_THICKNESS)
rib_pitch = RIB_WIDTH + RIB_SPACING
rib_count = int((PLATE_LENGTH - RIB_WIDTH) // rib_pitch)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_SPACING, RIB_HEIGHT), on=s3d.grid(rib_count, 1, rib_pitch), z=-RIB_HEIGHT)
s3d.join(plate, ribs)
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=plate.face("top"))
s3d.fillet(plate, FILLET_RADIUS, edges="top")
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")
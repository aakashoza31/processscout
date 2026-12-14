import sand3d as s3d

BASE_SIZE = 80
BASE_THICKNESS = 10
RIB_THICKNESS = 5
RIB_WIDTH = 5
RIB_SPACING = 10
CHAMFER_DIST = 2
HOLE_DIAMETER = 6
HOLE_OFFSET = BASE_SIZE / 4
DIAG_LENGTH = (BASE_SIZE - 2 * RIB_SPACING) * 1.4142
RIB_HEIGHT_CENTER = BASE_THICKNESS + RIB_THICKNESS / 2
CLEARANCE = BASE_THICKNESS + RIB_THICKNESS
CUTTER_DEPTH = CLEARANCE + 2 * CHAMFER_DIST

base = s3d.extrude("base", s3d.rect(BASE_SIZE, BASE_SIZE, chamfer=CHAMFER_DIST), BASE_THICKNESS)
vertical = s3d.at(s3d.extrude("vertical ribs", s3d.rect(RIB_WIDTH, BASE_SIZE - 2 * RIB_SPACING), RIB_THICKNESS), z=BASE_THICKNESS)
vertical = s3d.at(vertical, on=s3d.grid(2, 1, BASE_SIZE - RIB_WIDTH))
horizontal = s3d.at(s3d.extrude("horizontal ribs", s3d.rect(BASE_SIZE - 2 * RIB_SPACING, RIB_WIDTH), RIB_THICKNESS), z=BASE_THICKNESS)
horizontal = s3d.at(horizontal, on=s3d.grid(1, 2, 0, BASE_SIZE - RIB_WIDTH))
diagonal_a = s3d.at(s3d.extrude("diagonal rib", s3d.rect(RIB_WIDTH, DIAG_LENGTH), RIB_THICKNESS), z=BASE_THICKNESS, rz=45)
diagonal_b = s3d.at(s3d.copy(diagonal_a), rz=-45)
s3d.join(base, vertical, horizontal, diagonal_a, diagonal_b)
s3d.hole(base, HOLE_DIAMETER, on=[(0, 0), (HOLE_OFFSET, 0), (-HOLE_OFFSET, 0), (0, HOLE_OFFSET), (0, -HOLE_OFFSET)], depth=CUTTER_DEPTH)
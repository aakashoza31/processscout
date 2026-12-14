import sand3d as s3d
import math

BASE_WIDTH = 80.0
BASE_DEPTH = 50.0
BASE_HEIGHT = 40.0
CHAMFER = 1.0
NOTCH_WIDTH = 20.0
NOTCH_HEIGHT = 5.0
LENS_DIAMETER = 20.0
STUD_DIAMETER = 6.0
STUD_HEIGHT = 8.0
STUD_PROTRUDE = 4.0
HOLE_DIAMETER = 3.0
HOLE_CSK_DIAMETER = 6.0
HOLE_CSK_ANGLE = 90
STUD_X_POSITIONS = [-20.0, 20.0]

housing = s3d.extrude("CCTVHousing", s3d.poly([
    (-BASE_WIDTH / 2, -BASE_DEPTH / 2),
    ( BASE_WIDTH / 2, -BASE_DEPTH / 2),
    ( BASE_WIDTH / 2, BASE_DEPTH / 2 - NOTCH_HEIGHT),
    ( BASE_WIDTH / 2 - NOTCH_WIDTH, BASE_DEPTH / 2 - NOTCH_HEIGHT),
    ( BASE_WIDTH / 2 - NOTCH_WIDTH, BASE_DEPTH / 2),
    (-BASE_WIDTH / 2, BASE_DEPTH / 2),
]), BASE_HEIGHT)
s3d.chamfer(housing, CHAMFER, edges="top")
s3d.hole(housing, LENS_DIAMETER, depth=BASE_WIDTH + 2, on=s3d.Frame((0, BASE_DEPTH / 2 + CHAMFER / 2, 0), (0, 1, 0), (0, 0, 1)))
front_face_area = BASE_WIDTH * BASE_HEIGHT - math.pi * (LENS_DIAMETER / 2) ** 2 / 2
front_face_center_z = (BASE_WIDTH * BASE_HEIGHT * (BASE_HEIGHT / 2) - (math.pi * (LENS_DIAMETER / 2) ** 2 / 2) * (4 * (LENS_DIAMETER / 2) / (3 * math.pi))) / front_face_area
frames = [s3d.Frame((x, -BASE_DEPTH / 2, front_face_center_z), (0, -1, 0), (0, 0, 1)) for x in STUD_X_POSITIONS]
s3d.hole(housing, HOLE_DIAMETER, on=frames, csk=(HOLE_CSK_DIAMETER, HOLE_CSK_ANGLE))
studs = s3d.at(s3d.cylinder("Stud", STUD_DIAMETER, STUD_HEIGHT), on=[s3d.Frame((x, -BASE_DEPTH / 2 - STUD_PROTRUDE / 2, 0)) for x in STUD_X_POSITIONS])
s3d.join(housing, studs)
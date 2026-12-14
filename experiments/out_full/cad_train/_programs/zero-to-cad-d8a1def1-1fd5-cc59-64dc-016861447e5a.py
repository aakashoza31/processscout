import sand3d as s3d
import math
BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
SKIRT_HEIGHT = 12.0
TRI_SIDE = 60.0
CHAMFER_SIZE = 1.0
HOLE_DIA = 5.2
BASE_CORNER_RADIUS = 1.5
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
POCKET_PLANE_OFFSET = -2.0
POCKET_DEPTH = 4.0
triangle_height = math.sqrt(3) / 2 * TRI_SIDE
base = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
skirt_profile = s3d.poly([(-CHAMFER_SIZE / 2, 2 * triangle_height / 3 - CHAMFER_SIZE * math.sqrt(3) / 2), (-TRI_SIDE / 2 + CHAMFER_SIZE / 2, -triangle_height / 3 + CHAMFER_SIZE * math.sqrt(3) / 2), (-TRI_SIDE / 2 + CHAMFER_SIZE, -triangle_height / 3), (TRI_SIDE / 2 - CHAMFER_SIZE, -triangle_height / 3), (TRI_SIDE / 2 - CHAMFER_SIZE / 2, -triangle_height / 3 + CHAMFER_SIZE * math.sqrt(3) / 2), (CHAMFER_SIZE / 2, 2 * triangle_height / 3 - CHAMFER_SIZE * math.sqrt(3) / 2)])
skirt = s3d.extrude("Skirt", skirt_profile, SKIRT_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
s3d.join(base, skirt)
s3d.hole(base, HOLE_DIA, on=[(0, 2 * triangle_height / 3), (-TRI_SIDE / 2, -triangle_height / 3), (TRI_SIDE / 2, -triangle_height / 3)])
pocket_top = BASE_THICKNESS + SKIRT_HEIGHT + POCKET_PLANE_OFFSET
pocket = s3d.extrude("PocketCutter", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), POCKET_DEPTH, on=s3d.Frame((0, 0, pocket_top - POCKET_DEPTH)))
s3d.cut(base, pocket)
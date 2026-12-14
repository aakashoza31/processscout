import sand3d as s3d
import math

PLATE_WIDTH = 80
PLATE_DEPTH = 60
PLATE_THICKNESS = 8
GUSSET_BASE = 30
GUSSET_HEIGHT = 12
CHAMFER = 1

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER), PLATE_THICKNESS)
edge_length = math.hypot(GUSSET_BASE / 2, GUSSET_HEIGHT)
base_inset = GUSSET_BASE / 2 - CHAMFER
edge_x = GUSSET_BASE / 2 - CHAMFER * (GUSSET_BASE / 2) / edge_length
edge_y = CHAMFER * GUSSET_HEIGHT / edge_length
gusset_profile = s3d.poly([(-base_inset, 0), (base_inset, 0), (edge_x, edge_y), (CHAMFER * (GUSSET_BASE / 2) / edge_length, GUSSET_HEIGHT - CHAMFER * GUSSET_HEIGHT / edge_length), (-CHAMFER * (GUSSET_BASE / 2) / edge_length, GUSSET_HEIGHT - CHAMFER * GUSSET_HEIGHT / edge_length), (-edge_x, edge_y)])
gusset = s3d.at(s3d.extrude("Gusset", gusset_profile, PLATE_THICKNESS), z=PLATE_THICKNESS)
s3d.join(plate, gusset)
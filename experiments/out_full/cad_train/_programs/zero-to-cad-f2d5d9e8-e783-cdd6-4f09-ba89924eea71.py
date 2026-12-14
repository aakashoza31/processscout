import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_HEIGHT = 30.0
WEB_THICKNESS = 8.0
FLANGE_WIDTH = 12.0
EDGE_RADIUS = 7.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 4.0
CHAMFER_SIZE = 1.0

half_width = WEB_THICKNESS / 2.0
total_half = half_width + FLANGE_WIDTH
hole_offset = FLANGE_WIDTH / 2.0 - MOUNT_HOLE_OFFSET

rail = s3d.extrude("rail", s3d.poly([
    (-total_half, 0.0),
    (-total_half, RAIL_HEIGHT - EDGE_RADIUS),
    s3d.arc(center=(-half_width, RAIL_HEIGHT - EDGE_RADIUS), r=EDGE_RADIUS, start=180, end=90),
    (half_width, RAIL_HEIGHT),
    s3d.arc(center=(half_width, RAIL_HEIGHT - EDGE_RADIUS), r=EDGE_RADIUS, start=90, end=0),
    (total_half, 0.0),
]), RAIL_LENGTH)
s3d.chamfer(rail, CHAMFER_SIZE, edges="side", angle=20)
s3d.hole(rail, MOUNT_HOLE_DIA, on=s3d.Frame((0, RAIL_HEIGHT / 2.0, hole_offset), normal=(1, 0, 0), up=(0, 0, 1)))
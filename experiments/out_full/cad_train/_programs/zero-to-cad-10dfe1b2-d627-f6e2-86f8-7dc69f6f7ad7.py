import sand3d as s3d

BASE_WIDTH = 60
BASE_DEPTH = 30
TOP_DIAMETER = 40
CLAMP_HEIGHT = 80
RELIEF_WIDTH = 20
RELIEF_HEIGHT = 25
RELIEF_DEPTH = 10
MOUNT_HOLE_DIA = 8
MOUNT_HOLE_SPACING = 30
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1

bottom_section = s3d.at(s3d.rect(BASE_WIDTH, BASE_DEPTH), z=0)
top_section = s3d.at(s3d.circle(TOP_DIAMETER), z=CLAMP_HEIGHT)
clamp = s3d.loft("clamp", bottom_section, top_section)
s3d.hole(clamp, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
s3d.fillet(clamp, FILLET_RADIUS, edges="start")
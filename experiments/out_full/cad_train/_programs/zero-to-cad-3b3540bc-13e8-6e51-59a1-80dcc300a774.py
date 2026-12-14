import sand3d as s3d

OUTER_RADIUS = 25.0
BASE_HEIGHT = 20.0
TOP_STEP_HEIGHT = 8.0
TOP_STEP_RADIUS = 15.0
RIB_COUNT = 12
RIB_WIDTH = 2.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 12.0
BORE_DIAMETER = 6.0
CHAMFER_DISTANCE = 0.8

rib_plane_z = BASE_HEIGHT - RIB_HEIGHT / 2.0
rib_radius = TOP_STEP_RADIUS + RIB_THICKNESS / 2.0

base = s3d.cylinder("base", OUTER_RADIUS * 2, BASE_HEIGHT)
step = s3d.at(s3d.cylinder("top_step", TOP_STEP_RADIUS * 2, TOP_STEP_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, step)
rib_tool = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_THICKNESS, chamfer=CHAMFER_DISTANCE), RIB_HEIGHT), z=rib_plane_z)
ribs = s3d.at(rib_tool, on=s3d.ring(RIB_COUNT, rib_radius))
s3d.join(base, ribs)
s3d.hole(base, BORE_DIAMETER, depth=BASE_HEIGHT + TOP_STEP_HEIGHT + 2 * CHAMFER_DISTANCE)

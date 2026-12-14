import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
TAPER_HEIGHT = 10.0
TAPER_TOP_DIAMETER = 30.0
RIB_COUNT = 5
RIB_WIDTH = 2.0
RIB_HEIGHT = 1.5
CHAMFER_DISTANCE = 1.0
CENTRAL_BORE_DIAMETER = 10.0
CENTRAL_BORE_DEPTH = 5.0

outer_radius = CAP_OUTER_DIAMETER / 2
inner_cyl_height = CAP_HEIGHT - TAPER_HEIGHT
inner_cyl_radius = outer_radius - WALL_THICKNESS
cone_base_radius = inner_cyl_radius
cone_top_radius = TAPER_TOP_DIAMETER / 2
cone_height = cone_top_radius
rib_spacing = (CAP_HEIGHT - 2 * WALL_THICKNESS - RIB_COUNT * RIB_WIDTH) / (RIB_COUNT - 1)
rib_overlap = WALL_THICKNESS / 1000

body = s3d.cylinder("Cap", CAP_OUTER_DIAMETER, CAP_HEIGHT)
inner = s3d.cylinder("Interior cutter", 2 * inner_cyl_radius, inner_cyl_height)
s3d.cut(body, inner)
cone_tool = s3d.at(s3d.cone("Taper cutter", 2 * TAPER_HEIGHT, cone_height, d2=2 * cone_base_radius), z=inner_cyl_height)
s3d.cut(body, cone_tool)

def rib(z):
    ring = s3d.tube("Reinforcing rib", 2 * (inner_cyl_radius + rib_overlap), 2 * (inner_cyl_radius - RIB_HEIGHT), RIB_WIDTH)
    return s3d.at(ring, z=z)

for i in range(RIB_COUNT):
    rib_z = WALL_THICKNESS + i * (RIB_WIDTH + rib_spacing)
    s3d.join(body, rib(rib_z))

s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")
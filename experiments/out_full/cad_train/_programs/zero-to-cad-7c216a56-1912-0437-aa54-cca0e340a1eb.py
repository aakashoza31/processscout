import sand3d as s3d

OVERALL_DIAMETER = 80.0
OVERALL_HEIGHT = 20.0
HUB_DIAMETER = 30.0
HUB_HEIGHT = 10.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 5.0
RIB_WIDTH = 12.0
WASHER_POCKET_DIAMETER = 45.0
WASHER_POCKET_DEPTH = 5.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 6.0
HOLE_OFFSET_RADIUS = 25.0

base = s3d.cylinder("base", OVERALL_DIAMETER, OVERALL_HEIGHT)
s3d.join(base, s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT))
rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=OVERALL_DIAMETER / 2 + RIB_THICKNESS / 2)
s3d.chamfer(rib, CHAMFER_SIZE)
other_rib = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(base, rib, other_rib)
pocket_tool = s3d.cylinder("pocket cylinder", WASHER_POCKET_DIAMETER, WASHER_POCKET_DEPTH)
sphere_cap = s3d.sphere("pocket sphere", WASHER_POCKET_DIAMETER)
sphere_cap = s3d.at(sphere_cap, z=OVERALL_HEIGHT - WASHER_POCKET_DEPTH - WASHER_POCKET_DIAMETER / 2)
s3d.join(pocket_tool, sphere_cap)
s3d.cut(base, pocket_tool)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET_RADIUS))
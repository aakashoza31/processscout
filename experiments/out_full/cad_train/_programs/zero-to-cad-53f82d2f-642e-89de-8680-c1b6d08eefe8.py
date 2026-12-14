import sand3d as s3d

OUTER_DIAMETER = 60.0
WALL_THICKNESS = 5.0
HEIGHT = 30.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
TAP_DIAMETER = 6.0
CHAMFER_LEN = 1.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_COUNT = 6

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
groove_outer_radius = outer_radius - WALL_THICKNESS / 2
groove_inner_radius = inner_radius - GROOVE_WIDTH
rib_radius = inner_radius - RIB_THICKNESS / 2

body = s3d.tube("body", OUTER_DIAMETER, inner_radius * 2, HEIGHT)
groove = s3d.tube("groove", groove_outer_radius * 2, groove_inner_radius * 2, GROOVE_DEPTH)
groove = s3d.at(groove, z=HEIGHT / 2 - GROOVE_DEPTH / 2)
s3d.cut(body, groove)

def rib(on):
    part = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, WALL_THICKNESS)
    part = s3d.chamfer(part, CHAMFER_LEN / 2)
    return s3d.at(part, on=on, z=HEIGHT / 2 + RIB_HEIGHT / 2)

ribs = [rib(frame) for frame in s3d.ring(RIB_COUNT, rib_radius)]
s3d.join(body, ribs)
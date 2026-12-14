import sand3d as s3d

COVER_HEIGHT = 30.0
FLANGE_HEIGHT = 5.0
OUTER_DIAMETER = 60.0
FLANGE_DIAMETER = 80.0
STEM_DIAMETER = 20.0
WALL_THICKNESS = 3.0
TOP_FILLET_RADIUS = 2.0
EDGE_CHAMFER_DEPTH = 1.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 2.0
RIB_COUNT = 6

outer_radius = OUTER_DIAMETER / 2
flange_radius = FLANGE_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
height = COVER_HEIGHT + FLANGE_HEIGHT
chamfer_start_radius = flange_radius - EDGE_CHAMFER_DEPTH
chamfer_start_height = height - EDGE_CHAMFER_DEPTH
inner_chamfer_start_radius = inner_radius + EDGE_CHAMFER_DEPTH
profile = [
    (outer_radius, 0),
    (outer_radius, COVER_HEIGHT),
    (flange_radius, COVER_HEIGHT),
    (flange_radius, chamfer_start_height),
    (chamfer_start_radius + TOP_FILLET_RADIUS * (1 - 2**-0.5), chamfer_start_height + TOP_FILLET_RADIUS * 2**-0.5),
    (chamfer_start_radius + TOP_FILLET_RADIUS, height),
    (inner_chamfer_start_radius, height),
    (inner_chamfer_start_radius - TOP_FILLET_RADIUS * (1 - 2**-0.5), height - TOP_FILLET_RADIUS * 2**-0.5),
    (inner_radius, chamfer_start_height),
    (inner_radius, 0),
]
cover = s3d.revolve("Cover", profile)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), on=s3d.ring(RIB_COUNT, outer_radius - WALL_THICKNESS / 2 - RIB_THICKNESS / 2))
s3d.join(cover, ribs)
import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 5.0
LIP_HEIGHT = 2.0
LIP_EXTRA = 3.0
CHAMFER_SIZE = 2.0
RIB_COUNT = 6
RIB_WIDTH = 5.0
RIB_DEPTH = 2.5
DIMPLE_DIAMETER = 4.0
DIMPLE_GRID_X = 4
DIMPLE_GRID_Y = 4
DIMPLE_SPACING = 12.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
lip_outer_radius = outer_radius + LIP_EXTRA
top_z = PLATE_THICKNESS + LIP_HEIGHT
chamfer_top_radius = lip_outer_radius - CHAMFER_SIZE
dimple_depth = 1.0

washer = s3d.revolve("washer", [
    (inner_radius, 0),
    (inner_radius, PLATE_THICKNESS),
    (inner_radius, top_z),
    (lip_outer_radius, top_z),
    (lip_outer_radius, CHAMFER_SIZE),
    (chamfer_top_radius, 0),
])
s3d.hole(washer, DIMPLE_DIAMETER, depth=dimple_depth,
         on=s3d.grid(DIMPLE_GRID_X, DIMPLE_GRID_Y, DIMPLE_SPACING, DIMPLE_SPACING).move(z=top_z))
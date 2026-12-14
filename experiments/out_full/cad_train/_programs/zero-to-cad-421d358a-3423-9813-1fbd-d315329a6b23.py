import sand3d as s3d
BODY_DIAMETER = 80
BODY_HEIGHT = 70
WALL_THICKNESS = 5
RIDGE_WIDTH = 10
RIDGE_HEIGHT = 8
INLET_DIAMETER = 30
OUTLET_DIAMETER = 35
INLET_OFFSET = 15
OUTLET_OFFSET = 50
TOP_FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
MOUNTING_HOLE_DIA = 10
MOUNTING_HOLE_OFFSET = 25
NUMBER_MOUNTS = 4
outer_radius = BODY_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
ridge_outer_radius = outer_radius + RIDGE_WIDTH
profile = [(inner_radius, 0), (outer_radius - CHAMFER_DISTANCE, 0), (outer_radius, CHAMFER_DISTANCE), (outer_radius, BODY_HEIGHT - RIDGE_HEIGHT), (ridge_outer_radius, BODY_HEIGHT - RIDGE_HEIGHT), s3d.arc(center=(ridge_outer_radius - TOP_FILLET_RADIUS, BODY_HEIGHT - RIDGE_HEIGHT), r=TOP_FILLET_RADIUS, start=0, end=90), (inner_radius + TOP_FILLET_RADIUS, BODY_HEIGHT), s3d.arc(center=(inner_radius + TOP_FILLET_RADIUS, BODY_HEIGHT - TOP_FILLET_RADIUS), r=TOP_FILLET_RADIUS, start=90, end=180), (inner_radius, 0)]
body = s3d.revolve("body", profile)
s3d.hole(body, INLET_DIAMETER, on=s3d.Frame((outer_radius, INLET_OFFSET, 0), normal=(1, 0, 0)))
s3d.hole(body, OUTLET_DIAMETER, on=s3d.Frame((outer_radius, OUTLET_OFFSET, 0), normal=(1, 0, 0)))
s3d.hole(body, MOUNTING_HOLE_DIA, on=s3d.grid(NUMBER_MOUNTS, NUMBER_MOUNTS, MOUNTING_HOLE_OFFSET * 2, MOUNTING_HOLE_OFFSET * 2).move(z=BODY_HEIGHT))
import sand3d as s3d
CAP_OUTER_DIAMETER = 60.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
TAPER_LENGTH = 10.0
BORE_TOP_DIAMETER = 20.0
LIP_OVERHANG = 3.0
LIP_HEIGHT = 2.0
BASE_FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = 18.0
RELIEF_WIDTH = 10.0
RELIEF_DEPTH = 2.0
outer_radius_bottom = CAP_OUTER_DIAMETER / 2
outer_radius_with_lip = outer_radius_bottom + LIP_OVERHANG
inner_radius_bottom = outer_radius_bottom - WALL_THICKNESS
bore_top_radius = BORE_TOP_DIAMETER / 2
mid_x = (inner_radius_bottom + outer_radius_with_lip) / 2
profile = s3d.poly([(outer_radius_with_lip, 0), (outer_radius_with_lip, LIP_HEIGHT), (outer_radius_bottom, LIP_HEIGHT), (outer_radius_bottom, CAP_HEIGHT - TAPER_LENGTH), (inner_radius_bottom, CAP_HEIGHT - TAPER_LENGTH), (bore_top_radius, CAP_HEIGHT), s3d.arc(through=(mid_x, BASE_FILLET_RADIUS), to=(outer_radius_with_lip, 0))])
cap = s3d.revolve("cap", profile)
s3d.hole(cap, MOUNT_HOLE_DIAMETER, on=s3d.Frame((outer_radius_bottom - WALL_THICKNESS / 2, 0, CAP_HEIGHT / 2), normal=(0, 1, 0)))
relief = s3d.box("relief", RELIEF_DEPTH, RELIEF_WIDTH, CAP_HEIGHT)
s3d.at(relief, x=outer_radius_bottom - WALL_THICKNESS / 2, z=-CAP_HEIGHT / 2)
s3d.cut(cap, relief)
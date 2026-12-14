import sand3d as s3d

PLATE_WIDTH = 127.0
PLATE_HEIGHT = 285.75
PLATE_THICKNESS = 19.05
U_RADIUS = 12.7
U_OUTER_CENTER_Y = 142.875
U_INNER_CENTER_Y = 104.775
RECESS_DEPTH = 6.35
HOLE_RADIUS = 3.175

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
recess_profile = s3d.poly([
    s3d.arc(center=(0, U_OUTER_CENTER_Y), r=U_RADIUS, start=0, end=180),
    ( -U_RADIUS, U_INNER_CENTER_Y),
    s3d.arc(center=(0, U_INNER_CENTER_Y), r=U_RADIUS, start=180, end=360),
])
recess_tool = s3d.extrude("U recess cutter", recess_profile, RECESS_DEPTH)
recess_tool = s3d.at(recess_tool, z=PLATE_THICKNESS - RECESS_DEPTH)
s3d.cut(plate, recess_tool)
s3d.hole(plate, HOLE_RADIUS * 2, on=[(0, 104.775), (0, 130.175)])
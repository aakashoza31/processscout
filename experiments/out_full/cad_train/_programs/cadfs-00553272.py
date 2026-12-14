import sand3d as s3d

PLATE_X = 250
PLATE_Y = 250
THICKNESS = 10
HANDLE_Y = 55
HANDLE_X = 110
RAIL = 10
HOLE_D = 4
HOLE_PITCH = 190

plate = s3d.box("plate", PLATE_X, PLATE_Y, THICKNESS)
handle_profile = s3d.poly([(-HANDLE_X / 2, 0), (-HANDLE_X / 2 + RAIL, 0), (-HANDLE_X / 2 + RAIL, HANDLE_Y - RAIL), (HANDLE_X / 2 - RAIL, HANDLE_Y - RAIL), (HANDLE_X / 2 - RAIL, 0), (HANDLE_X / 2, 0), (HANDLE_X / 2, HANDLE_Y), (-HANDLE_X / 2, HANDLE_Y)])
handle = s3d.extrude("handle", handle_profile, THICKNESS)
handle = s3d.at(handle, y=PLATE_Y / 2, z=0)
s3d.join(plate, handle)
s3d.hole(plate, HOLE_D, on=s3d.grid(1, 2, 0, HOLE_PITCH))
import sand3d as s3d
OUTER_DIAMETER = 76.2
INNER_DIAMETER = 71.12
BODY_HEIGHT = 50.8
BOTTOM_THICKNESS = 5.08
BODY_EDGE_RADIUS = 5.08
HANDLE_EDGE_RADIUS = 4.5
HANDLE_LENGTH = 57.15
HANDLE_WIDTH = 9.906
HANDLE_HEIGHT = 9.906
HANDLE_CENTER_HEIGHT = 45.8
HANDLE_INTERSECTION = 3.0
pot = s3d.cylinder("pot", OUTER_DIAMETER, BODY_HEIGHT)
s3d.fillet(pot, BODY_EDGE_RADIUS, edges=["top", "bottom"])
cavity = s3d.extrude("cavity", s3d.circle(INNER_DIAMETER), BODY_HEIGHT, on=s3d.Frame((0, 0, BOTTOM_THICKNESS)))
s3d.cut(pot, cavity)
handle_x = -(OUTER_DIAMETER / 2 - HANDLE_INTERSECTION) - HANDLE_LENGTH / 2
handle = s3d.box("handle", HANDLE_LENGTH, HANDLE_WIDTH, HANDLE_HEIGHT)
s3d.fillet(handle, HANDLE_EDGE_RADIUS)
handle = s3d.at(handle, x=handle_x, z=HANDLE_CENTER_HEIGHT - HANDLE_HEIGHT / 2)
s3d.join(pot, handle)
s3d.transform(pot, x=27.08, z=-0.6618)
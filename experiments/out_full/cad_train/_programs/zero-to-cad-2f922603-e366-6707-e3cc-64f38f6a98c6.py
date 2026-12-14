import sand3d as s3d
import math

INLET_RADIUS = 10.0
OUTLET_RADIUS = 30.0
TUBE_LENGTH = 80.0
WALL_THICKNESS = 2.0
PROFILE_STEPS = 8
HOLE_DIAMETER = 4.0
HOLE_ROWS = 4
HOLE_COLUMNS = 6
HOLE_SPACING = 8.0
CHAMFER_SIZE = 0.5

slope = (OUTLET_RADIUS - INLET_RADIUS) / TUBE_LENGTH
normal = math.sqrt(1 + slope ** 2)
inner_z = WALL_THICKNESS / normal
inner_r = WALL_THICKNESS * normal
bottom_z = CHAMFER_SIZE
bottom_r = INLET_RADIUS + slope * bottom_z
top_z = TUBE_LENGTH - CHAMFER_SIZE
top_r = INLET_RADIUS + slope * top_z

shell = s3d.revolve("Hollow tapered tube", [
    (INLET_RADIUS - CHAMFER_SIZE, 0),
    (bottom_r, bottom_z),
    (top_r, top_z),
    (OUTLET_RADIUS - CHAMFER_SIZE, TUBE_LENGTH),
    (OUTLET_RADIUS - inner_r, TUBE_LENGTH - inner_z),
    (INLET_RADIUS + slope * inner_z - inner_r, inner_z),
])
s3d.hole(shell, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))
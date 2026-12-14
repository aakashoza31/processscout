import sand3d as s3d

OUTER_SIDE = 60.0
TUBE_LENGTH = 100.0
WALL_THICKNESS = 1.0
PROTRUSION_WIDTH = 10.0
PROTRUSION_HEIGHT = 30.0
RELIEF_WIDTH = 30.0
RELIEF_HEIGHT = 8.0
RELIEF_DEPTH = 15.0
SCREW_DIAMETER = 4.0
HOLE_COUNT = 5
CHAMFER_SIZE = 0.5

half = OUTER_SIDE / 2
# Rounded to 0.01 mm: intersections of edges shifted inward by the wall thickness.
INNER_PROFILE = [(-29.0, -29.0), (29.47, -29.0), (39.0, -14.70), (39.0, 14.70), (29.47, 29.0), (-29.0, 29.0)]
outer = s3d.extrude("Housing", s3d.poly([(-half, -half), (half, -half), (half + PROTRUSION_WIDTH, -PROTRUSION_HEIGHT / 2), (half + PROTRUSION_WIDTH, PROTRUSION_HEIGHT / 2), (half, half), (-half, half)], chamfer=CHAMFER_SIZE), TUBE_LENGTH)
inner = s3d.extrude("Cavity", s3d.poly(INNER_PROFILE, chamfer=CHAMFER_SIZE), TUBE_LENGTH - 2 * WALL_THICKNESS)
inner = s3d.at(inner, z=WALL_THICKNESS)
s3d.cut(outer, inner)
relief = s3d.box("Relief tool", RELIEF_DEPTH + WALL_THICKNESS, RELIEF_WIDTH, RELIEF_HEIGHT)
relief = s3d.at(relief, x=half + PROTRUSION_WIDTH - RELIEF_DEPTH / 2, y=PROTRUSION_WIDTH / 2 + WALL_THICKNESS, z=TUBE_LENGTH / 2 - RELIEF_HEIGHT / 2)
s3d.cut(outer, relief)
hole_spacing = (TUBE_LENGTH - 2 * WALL_THICKNESS - 20) / (HOLE_COUNT - 1)
hole_frames = [s3d.Frame((0, PROTRUSION_WIDTH / 2 + WALL_THICKNESS, TUBE_LENGTH / 2 + offset), normal=(1, 0, 0), up=(0, 0, 1)) for offset in (-2 * hole_spacing, -hole_spacing, 0, hole_spacing, 2 * hole_spacing)]
s3d.hole(outer, SCREW_DIAMETER, on=hole_frames)

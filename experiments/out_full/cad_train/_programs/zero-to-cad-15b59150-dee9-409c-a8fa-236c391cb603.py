import sand3d as s3d

SHAFT_DIAMETER = 30.0
COLLAR_THICKNESS = 5.0
COLLAR_WIDTH = 20.0
INNER_RING_RADIAL_EXTENSION = 2.0
INNER_RING_AXIAL_LENGTH = 6.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_HEAD_DIAMETER = 8.0
SET_SCREW_HEAD_DEPTH = 2.5
OUTER_CHAMFER_DISTANCE = 2.0

inner_radius = SHAFT_DIAMETER / 2
outer_radius = inner_radius + COLLAR_THICKNESS
total_length = COLLAR_WIDTH + INNER_RING_AXIAL_LENGTH
ring_outer_radius = inner_radius + INNER_RING_RADIAL_EXTENSION
hole_z = total_length / 2

collar = s3d.cylinder("collar", 2 * outer_radius, total_length)
s3d.chamfer(collar, OUTER_CHAMFER_DISTANCE, edges=["top", "bottom"], angle=30)
s3d.hole(collar, SHAFT_DIAMETER, depth=total_length + COLLAR_THICKNESS)
s3d.hole(collar, 2 * ring_outer_radius, depth=INNER_RING_AXIAL_LENGTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))
s3d.hole(collar, SET_SCREW_DIAMETER, on=s3d.Frame((outer_radius, 0, hole_z), normal=(1, 0, 0), up=(0, 0, 1)), depth=outer_radius + COLLAR_THICKNESS, cbore=(SET_SCREW_HEAD_DIAMETER, SET_SCREW_HEAD_DEPTH))